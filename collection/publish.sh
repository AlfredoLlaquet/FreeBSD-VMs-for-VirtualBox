#!/usr/bin/env bash
# Publish only the files whose names, lengths and digests were checked here.
set -euo pipefail

edition=${1:?Specify the edition.}
output=$(realpath -e -- "${2:?Specify the release directory.}")
tag=${3:?Specify a new release tag.}
root=$(cd "$(dirname "$0")/.." && pwd)
export GH_REPO=${GITHUB_REPOSITORY:?}
target=${RELEASE_TARGET:-${GITHUB_SHA:?}}
if [[ ${GITHUB_REF_NAME:?} != development || $GH_REPO != "$(jq -er .repository "$root/collection/verified-releases.json")" ]]; then
    echo "Publish trial ZIPs from the collection's development branch only." >&2
    exit 1
fi
tag_options=(--verify-tag)
if [[ $edition =~ ^(ghostbsd|nomadbsd|hellosystem)$ && $tag == "development-$edition-$GITHUB_RUN_ID-$GITHUB_RUN_ATTEMPT" ]]; then
    tag_options=()
elif [[ $tag != "development-zip-$edition-$GITHUB_RUN_ID-$GITHUB_RUN_ATTEMPT" ]]; then
    echo "The trial tag must identify this edition, run and attempt." >&2
    exit 1
fi
name=$(jq -er --arg key "$edition" '.[$key].name' "$root/collection/editions.json")
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$output"
sha256sum -c SHA256SUMS-downloads.txt
shopt -s nullglob
archives=(*.zip)
[[ ${#archives[@]} == 1 ]]
archive=${archives[0]}
parts=("${archive%.zip}".z[0-9][0-9])
files=("${parts[@]}" "$archive" SHA256SUMS-downloads.txt START-HERE.txt IMAGE-INFO.txt verification.txt PACKAGES.txt desktop.png)
for extra in before-login.png terminal.png 4096-MB.txt; do
    if [[ -s $extra ]]; then files+=("$extra"); fi
done
for file in "${files[@]}"; do
    [[ -s $file && -f $file && ! -L $file ]]
    printf '%s\t%s\tsha256:%s\n' "$file" "$(stat -c %s "$file")" "$(sha256sum "$file" | cut -d' ' -f1)"
done | LC_ALL=C sort > "$work/local.tsv"
{
    echo "## $name for VirtualBox"
    echo
    if (( ${#parts[@]} )); then
        echo 'Download these files into the same folder.'
        echo
        printf -- '- %s\n' "${parts[@]}" "$archive"
        echo
        echo "Open **$archive** with an archive manager that supports split ZIP files. Choose **Extract** once."
    else
        echo "Download **$archive** and extract its contents."
    fi
    echo
    echo 'Open **START-HERE.txt** in the extracted folder for the VirtualBox settings and sign-in instructions. The operating system is already installed on the accompanying virtual disk.'
    echo
    echo "[Read the setup guide](https://github.com/$GH_REPO#readme) · [See the packaging run](https://github.com/$GH_REPO/actions/runs/$GITHUB_RUN_ID)"
} > "$work/notes.md"
# Use a unique tag. A retry can recover a draft or confirm an identical release.
if ! gh release view "$tag" --json isDraft,apiUrl > "$work/release.json" 2>/dev/null; then
    gh release create "$tag" --draft --prerelease "${tag_options[@]}" --target "$target" --latest=false \
       --title "$name for VirtualBox" --notes-file "$work/notes.md"
    # GitHub can take a moment to list a draft it has just accepted.
    for attempt in {1..30}; do
        if gh release view "$tag" --json isDraft,apiUrl > "$work/release.json"; then break; fi
        if (( attempt == 30 )); then
            echo "GitHub accepted the draft for $tag but has not listed it. Inspect the draft before retrying." >&2
            exit 1
        fi
        sleep 2
    done
fi
id=$(jq -er '.apiUrl | split("/") | last | select(test("^[0-9]+$"))' "$work/release.json")
draft=$(jq -r '.isDraft' "$work/release.json")
if [[ $draft == true ]]; then
    gh release upload "$tag" "${files[@]}" --clobber
fi
for attempt in {1..30}; do
    gh api --paginate "repos/$GH_REPO/releases/$id/assets" --jq '.[] | [.name,.size,.digest] | @tsv' \
       | LC_ALL=C sort > "$work/github.tsv"
    if cmp -s "$work/local.tsv" "$work/github.tsv"; then break; fi
    sleep 2
done
diff -u "$work/local.tsv" "$work/github.tsv"
if [[ $draft == true ]]; then
    gh release edit "$tag" --draft=false --prerelease --latest=false --notes-file "$work/notes.md"
fi
gh api "repos/$GH_REPO/releases/$id" | jq -e --arg tag "$tag" '
    select(.tag_name == $tag and .draft == false and .prerelease == true)
    | {url: .html_url, id, files: [.assets[].name]}'

# Some workflows run the public download check as a separate step.
if [[ -z ${CHECK_RUN:-} ]]; then
    python3 "$root/collection/audit.py" "$GITHUB_REPOSITORY" "$tag" "$output/IMAGE-INFO.txt"
fi
