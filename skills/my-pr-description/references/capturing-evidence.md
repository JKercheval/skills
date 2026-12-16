# Capturing evidence of a change

Use these commands to capture screenshots and recordings for a pull request. The Playwright commands were run on 2026-12-16 with Playwright CLI 1.59, and the `gh` commands on 2026-11-02 with gh 2.103. Check `playwright-cli --help` for the installed version's options.

## Default: the Playwright CLI

Use it in Claude Code and in Codex. It runs its own browser from shell commands, needs no login, and shows nothing from the user's own browser sessions.

- Check for the CLI with `playwright-cli --help`. If it is missing, say so in the description. To install it, run `npm install -g @playwright/cli@latest`.
- Serve the page over HTTP. For a static page, run `python3 -m http.server 8765 --bind 127.0.0.1` from the folder containing the page. The CLI rejects `file:` URLs, which can leave you with a blank screenshot.
- Create a temporary directory with `mktemp -d` and run every CLI command from it. The CLI writes its snapshots and console logs to `.playwright-cli/` in the current directory, so they stay out of the repository.
- Use the temporary directory's name as `<session>` in every command. A command without `-s` goes to a session named `default`, which another agent on this computer may be using. Open the page with `playwright-cli -s=<session> open http://127.0.0.1:8765`.
- Run `playwright-cli -s=<session> snapshot` to get element references such as `e7` from the snapshot in `.playwright-cli/`. Use them in `playwright-cli -s=<session> click e7` or `playwright-cli -s=<session> fill e6 "<text>"`. The commands take refs, not CSS selectors.
- Capture a screenshot with `playwright-cli -s=<session> screenshot --filename=<path>.png`. Give `--filename` an absolute path, because the commands run from the temporary directory.
- Start a recording with `playwright-cli -s=<session> video-start`. Perform the interactions and save the file with `playwright-cli -s=<session> video-stop --filename=<path>.webm`. The file name goes on `video-stop`, and `video-start` takes no options.
- To inspect a recording, extract frames with `ffmpeg -i <path>.webm -vf fps=5 <folder>/%03d.png` when ffmpeg is installed, and view them.
- When done, run `playwright-cli -s=<session> close`, stop any server you started, and delete the temporary directory. Leave a `.playwright-cli/` directory in the repository alone, because it may hold another session's files.
- In Codex, the default sandbox blocks the browser and `git fetch`. Switchboard runs Codex without the sandbox. In a Codex session started by hand, approve the escalation when Codex asks for it.

## Only when a screenshot needs the user's logged-in session: Claude in Chrome

Claude Code only. Start with `claude --chrome`, or turn on "Enabled by default" with `/chrome`. Ask for a screenshot saved to disk, or a GIF of a flow; the reply gives the file path. It drives the user's own Chrome, so a screenshot of a logged-in page shows their account details. Look at it before referencing it.

## Terminal

Paste the command and its output into the description. That is clearer than a recording. When a recording is wanted anyway, VHS (charmbracelet) renders a GIF or mp4 from a `.tape` script. It needs `vhs`, `ttyd`, and `ffmpeg`.

## Where the files go

- `.pr-evidence/<branch>/` in the repository's folder.
- Exclude it from git without changing the repo: `echo '.pr-evidence/' >> "$(git rev-parse --git-path info/exclude)"`. Run it once per repository; its worktrees share the exclude list.
- Use filenames unique to this run for new captures. Delete only unused captures you created. Keep the final media, `pr-title.txt` and `pr-body.md` together. Leave any files from earlier runs alone.

## Attaching to the pull request

- `gh pr create --title "<title>" --body-file <file> --attach <path>` uploads each file and replaces a local path referenced in the body as `![alt](<path>)` with the uploaded file. Paths in the body resolve against the body file's folder first and the working directory second, so run it from the repository's root folder. `gh pr edit --attach` and `gh pr comment --attach` do the same for an open PR. Up to 50 files per command.
- Needs `gh` 2.99.0 or later (`gh --version`) and write access to the repository. Not available on GitHub Enterprise Server.
- Formats: PNG, JPEG, GIF, WebP, SVG, MP4, MOV, WebM. Limits: 10 MB for images and GIFs; video 10 MB on free plans and 100 MB on paid ones.
- If some uploads fail, the PR is still created with the ones that succeeded, and the command exits non-zero after printing the PR's URL.
- Anyone with the uploaded file's URL can view it without logging in, even on a private repository.
