# Release checklist

Use patch tags for corrections, minor tags for compatible additions, and major tags for breaking installation or invocation changes. The tag versions the repository release and ZIP. Package the Skill frontmatter with the rest of the checked-in Skill files.

1. Add the bilingual notes under `## vMAJOR.MINOR.PATCH` in [CHANGELOG.md](CHANGELOG.md).
2. Run the checks below. For updates to the example, render it and refresh the committed `examples/model_comparison/model-comparison.png` from `dist/example/`.
3. Commit the release changes to `main` and check that the GitHub Actions **Check** workflow passes on that commit.

```sh
python3 -m pip install -r examples/model_comparison/requirements.txt 'PyYAML>=6,<7'
MPLBACKEND=Agg python3 -m unittest discover -s tests -v
```

From the release commit, replace the example `tag` with the selected changelog heading. Build the archive directly from the annotated tag so its contents match the version on GitHub.

```sh
tag='vMAJOR.MINOR.PATCH'
asset="dist/mcm-icm-figure-aesthetics-$tag.zip"
notes="dist/$tag-notes.md"
mkdir -p dist
awk -v heading="## $tag" '
  $0 == heading { found=1; next }
  found && /^## / { exit }
  found { print }
' CHANGELOG.md > "$notes"
test -s "$notes" &&
  git tag -a "$tag" -m "Release $tag" &&
  git archive --format=zip --prefix=mcm-icm-figure-aesthetics/ \
    --output "$asset" "$tag" -- SKILL.md references/ &&
  git push origin "refs/tags/$tag" &&
  gh release create "$tag" "$asset" --verify-tag --latest \
    --title "$tag" --notes-file "$notes"
```

Finally, download the asset from [Latest release](https://github.com/adrian-cx/mcm-icm-figure-aesthetics/releases/latest) and compare it with your local archive. Check that the ZIP opens to `mcm-icm-figure-aesthetics/SKILL.md` with `references/` alongside it.
