# Preview and publish the refreshed profile

This package is an updated set of files for the profile README repository that already exists at **https://github.com/Jidnyasa-P/Jidnyasa-P**. Do not create a second profile repository.

## Preview locally

1. Extract the ZIP.
2. Open `README.md` in VS Code.
3. Use a Markdown preview extension to inspect the layout. The local preview may not perfectly match GitHub's sanitization and table rendering.
4. Open each SVG in a browser to inspect the hero, cards, proof strip, and footer. The SVGs include static artwork behind their subtle motion, so they remain readable when animation is disabled.

## Replace the files in GitHub Desktop

1. Clone your existing `Jidnyasa-P/Jidnyasa-P` repository in GitHub Desktop if you do not already have a local copy.
2. Copy the package's `README.md` into the local repository root, replacing the old one.
3. Copy the package's `assets/` folder into the local repository, replacing the old assets folder so the new SVG card assets are included.
4. Review the changes in GitHub Desktop. The package does not include your `.git` history and will not overwrite it.
5. Commit locally, then choose **Push origin** to publish the changes.
6. Refresh https://github.com/Jidnyasa-P to review the live profile.

## What changed

- Rebuilt the hero with a more distinctive editorial nameplate, neural/orbital technical artwork, and restrained SVG motion.
- Added three custom project-card SVGs with real project descriptions and technology chips.
- Added a verified profile-highlight strip for the CGPA and hackathon achievements.
- Reworked the project section using HTML image cards rather than Markdown headings embedded in table cells. This avoids the flattening seen in the earlier version.
- Improved the experience and skills layout and reduced generic filler.
- Kept only the live GitHub contribution calendar; no generated language percentages, streaks, ranking, or GitHub stat counts are displayed.
- No phone number, API token, or secret is included.

## Project link notes

- **OsteoAI:** links to the public team repository and the deployed frontend demo.
- **PharmaGuard:** links directly to your public repository. Its deployment URL was not independently reachable during this review, so it is not presented as a verified live-demo link.
- **IP-SAKTI Sahayak:** links to the public team repository and the deployed application.

All project cards remain useful as static images if SVG animation is unsupported. GitHub does not run JavaScript or custom page CSS in README files, so the design uses GitHub-compatible Markdown, HTML tables, and SVG image embeds.
