# Profile design

Original artwork, dark navy / cyan / blue, animated SVGs and locally stored icons.

## Visual references

- [Aqua Launch](https://github.com/Jenesyx/pretty-github/tree/master/Aqua-Launch): cohesive visual sections and motion.
- [RyMe.md](https://github.com/ryanpolasky/ryme.md): self-contained SVG animation and typographic hierarchy.
- [DenverCoder1](https://github.com/DenverCoder1/DenverCoder1): technology icons and linked project presentation.

The banner, wireframe torus, section marks, project illustrations, and training motif are original vector compositions. Project artwork is illustrative, not a screenshot. No statistics or contribution counts are invented.

Technology logos are from [Devicon](https://github.com/devicons/devicon), with the upstream license in `assets/icons/LICENSE`. Logos belong to their respective owners.

## Updating

Run `python3 scripts/build.py` to regenerate the artwork, README, and local preview. Edit content and layout in that script. The preview uses the same README markup and image assets. It approximates GitHub's document styling; GitHub controls the final container and typography.

`preview.html` opens directly from disk with no dependencies. Narrow screens use alternate SVG compositions through `<picture>`. Motion uses SVG animation, with no JavaScript in the published profile.
