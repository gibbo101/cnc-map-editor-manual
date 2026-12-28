# Map editor manual: rules for writing it

How C&C Map Editor works, for people who make maps and missions, for mod authors and for agents. Written as an Obsidian
vault, a companion to the Red Alert Remastered Modding Field Manual and the OCC manual.

## Public
The site is https://gibbo101.github.io/cnc-map-editor-manual/, built by Quartz (`site/`) on every push to `main`. So a push
publishes. Write no IPs, hostnames, Steam accounts, machine paths, emails or real names. The maintainer is Gibbo101.

## Which manual
- How the game reads a map, or behaves, goes in the Field Manual. A page here links to it.
- The full format of `mapeditor.json` stays in the editor's repo (`docs/mapeditor-json.md`). The page here shows how to start.
- Here: what the editor does and how to use it. One home per fact.

## Every page
- EA's disclaimer at the top: "EA has not endorsed and does not support this product."
- Opens with "When you need this". Ends with "How it was verified": what was run or read.
- Frontmatter carries `title`, `description`, `tags`, `holds_for` (editor version), `status` and `unproven`.
- A new page gets a line in `README.md` and `llms.txt`. What is in `unproven` gets a row in `still-open.md`.
- Written for people who make maps: say what to press and what they see. Buttons and messages are quoted as the window shows them.
- A page says only what the editor does on its main branch.

## Pictures
- From the editor itself, in `img/`. Retake one when the window it shows changes.
- Only maps made for the manual: never EA's own missions, or someone else's map without their leave.
- Check each for user names, paths and mods that aren't public.

## Check it
`python3 check.py` tests links, anchors, pictures, frontmatter and the page lists.
