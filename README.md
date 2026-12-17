# HumanTouch

## In plain words

<p align="center"><img src="docs/img/before-after.png" alt="HumanTouch: a real text before and after /human" width="100%"></p>

**What it does:** Writing instructions for AI assistants such as ChatGPT, Claude and Gemini. You give it a text. It makes the text clearer and removes empty phrases, but it keeps every fact and your own voice. In the skill version, it also removes invisible characters from a text and shows what hidden data a file holds, for example the camera data in a photo.

**For whom:** Anyone who writes with help from an AI assistant.

**Can I use it?** Yes, if you already use an AI assistant. The project page shows how to add it.

**En palabras sencillas (español):** Instrucciones de escritura para asistentes de IA como ChatGPT, Claude y Gemini. Le das un texto. Lo deja más claro y quita las frases vacías, pero conserva cada dato y tu propia voz. En la versión skill, también quita caracteres invisibles de un texto y muestra qué datos ocultos lleva un archivo, por ejemplo los datos de la cámara en una foto.

**Para quién:** Cualquier persona que escribe con ayuda de un asistente de IA.

**¿Puedo usarlo?** Sí, si ya usas un asistente de IA. La página del proyecto explica cómo añadirlo.

New to these words? A short glossary (repository, open source, plugin, Docker and more) is on https://obywans.github.io/

¿No conoces estas palabras? Hay un glosario corto (repositorio, código abierto, plugin, Docker y más) en https://obywans.github.io/

HumanTouch is a set of writing instructions you can run in any AI assistant — it is not tied to one product. However you run it, it does the same three things to the text you give it (the skill form adds two local technical operations, listed after them):

- **Rewrite** (the default): makes the writing clearer, more varied, and free of filler and formulaic patterns, while keeping every fact, claim, name, date, and the author's own voice exactly as given. You can give a sample of your own writing to match, and when a text is generic because details are missing, it asks you up to three questions instead of inventing answers.
- **Code-safe rewrite**: the same, but for text mixed with code — fenced code blocks, inline code, commands, identifiers, URLs, and configuration values are left byte-for-byte untouched.
- **Source review**: checks a draft's claims against sources you supply, flags unsupported claims and missing or mismatched citations, and never invents a reference.

In the skill form, three further, separate operations run local scripts (see "Technical modes: Clean, Metadata and Audit"):

- **Clean**: finds and removes invisible or anomalous Unicode (zero-width characters, odd spaces, direction marks, hidden tag characters, control characters) in text and in TXT, Markdown, HTML and DOCX files, and extracts and cleans the text of PDFs. It never changes wording and always reports what it changed.
- **Metadata**: shows what a file reveals (EXIF, XMP, IPTC, Office and OpenDocument properties, PDF info, HTML meta, SVG, EPUB, MP3, MP4/M4A and AVIF/HEIC) and explains it. It also lists names of AI tools in software and generator fields, generation records and AI labels (IPTC DigitalSourceType). Each one is a claim made inside the file, not proof of AI authorship. It removes metadata only with your explicit consent, from JPEG, PNG, Office, PDF, HTML, EPUB, MP3 and MP4/M4A files. C2PA content credentials and digital signatures are preserved by default; with the explicit `--remove-provenance` option (JPEG and PNG, dry run first) the credentials can be removed from a new copy.
- **Audit**: report-only detection of hidden watermark carriers in text and files (variation selectors, combining joiners, noncharacters, reserved and private-use code points, deprecated format controls, look-alike letters inside Latin words, plus everything Clean finds) and of provenance markers (C2PA, signatures) by presence, and of AI-tool names and AI labels (from about 50 tools, such as ChatGPT, Claude, Gemini, Midjourney and Stable Diffusion). It changes nothing (Clean then removes the stray invisible ones it flagged) and says plainly what it cannot see: statistical watermarks in word choice need the provider's secret key and cannot be confirmed or ruled out locally.

**What it is for:** better writing. Clearer, more specific, more varied text in the register you need.

**What it is not:** a tool for AI-detection evasion or disguising plagiarism. It does not target any detector, promise a score, verify sources it cannot access, or claim that paraphrased copied work is original.

## One set of rules, several hosts

The writing rules and modes live in `skills/human/SKILL.md` for the skill form; the same rules in host-neutral form live in `adapters/shared/CORE-PROMPT.md`. Neither needs an MCP server or any other external service; both are instructions only, and whichever assistant you run them in does the actual writing. Only the skill form (`skills/human/`) can check its own version and, with your consent, update itself — see "Auto-update" below. The portable adapters below are plain text you paste into another assistant; they cannot run scripts, so they have no update mechanism and never will — update them by pasting in a newer version yourself.

See [Install](#install) for every host.


The ChatGPT/Codex portable plugin format is documented by [OpenAI](https://developers.openai.com/plugins/build/plugins). ChatGPT Custom Instructions are an account setting, not local inference ([OpenAI instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)). Gemini Gems accept reusable instructions ([Google instructions](https://support.google.com/gemini/answer/15236405)). For local llama.cpp, the system message is passed by the client with each chat request ([llama.cpp server guide](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)).

**Local means local only when you use a model running on your device.** The same prompt can be used in ChatGPT, Codex, or Gemini, but those services process your conversation according to their own cloud settings. This package does not make those services local.

This package is version `3.6.1`.

## Install

HumanTouch is one skill. It has one route for Claude Code: the skill folder. The command is always `/human`.

**Requirement:** Python 3.9 or newer, and git. Use `python3` on macOS and Linux. Use `py -3` or `python` on Windows.

**macOS and Linux:**

```sh
git clone https://github.com/obywans/human-touch ~/.human-touch && sh ~/.human-touch/install.sh
```

**Windows (PowerShell):**

```powershell
git clone https://github.com/obywans/human-touch $env:USERPROFILE\.human-touch; powershell -ExecutionPolicy Bypass -File $env:USERPROFILE\.human-touch\install.ps1
```

The installer keeps one clone in `~/.human-touch`. It links the clone into the skills folder of each host. It never overwrites a file or folder that exists. Options: `--claude`, `--agents`, `--gemini-command` (`-Claude`, `-Agents`, `-GeminiCommand` on Windows).

**Update.** Each time you run `/human`, the skill checks for a new version first. The check contacts GitHub at most once in an hour. If a new version exists, `/human` asks you after the answer. You can also run `git -C ~/.human-touch pull`.

**Package routes.** The files `human-skill.zip` (claude.ai) and `human-touch.mcpb` (Claude Desktop) cannot update themselves. The skill tells you the new version number and the release link. Download the new file from the release page and upload or install it again.

### Hosts

| Host | How to install | Command | Tested by the maintainer |
|---|---|---|---|
| Claude Code | installer, option `--claude` | `/human` | Yes, on macOS, in a new session |
| Codex CLI, IDE, ChatGPT desktop | installer, option `--agents` | `$human` (Codex uses `$`, not `/`) | Yes, `$human audit` on macOS with Codex CLI |
| Gemini CLI | installer, options `--agents` and `--gemini-command` | `/human` | No. Gemini CLI is not on the test machine |
| Claude Desktop, Cursor, LM Studio | MCP server (see below) | tools `human_audit`, `human_clean`, `human_metadata_inspect`, `human_update_check` | Protocol: yes. Inside the desktop apps: no |
| claude.ai (web, desktop, phone) | upload `human-skill.zip` (Customize, Skills, Upload a skill) | no slash command is documented | No |
| ChatGPT, field "Customize ChatGPT" | paste `adapters/chatgpt/CUSTOM-INSTRUCTIONS.md` (short text, fewer rules) | none. These hosts have no slash commands | Not applicable. Text only |
| ChatGPT Projects and Custom GPTs | paste `adapters/chatgpt/PROJECT-INSTRUCTIONS.md` (all the rules) in the Instructions field | none | Not applicable. Text only |
| Gemini app, Gems | paste `adapters/gemini/GEM.md` | none | Not applicable. Text only |
| Local Qwen, llama.cpp, other local models | paste `adapters/local-qwen/SYSTEM-PROMPT.md` as the system prompt | none | Not applicable. Text only |
| Open WebUI | use an MCP-to-OpenAPI proxy, for example `mcpo` | tools | No |

Text-only hosts get the writing rules only. They do not get Clean, Metadata or Audit. No phone app runs local scripts.

ChatGPT has two texts. The short text fits the 1,500-character field "Customize ChatGPT", so it has fewer rules. The full text has the same rules as the Gemini and local prompts. Use the full text where the field accepts it, for example in a Project or a Custom GPT.

**Help us test.** The maintainer tested only the rows marked "Yes". Please test your host and your system. Then open an issue at https://github.com/obywans/human-touch/issues. Write your operating system, your host, and the result.

### MCP server

The file `mcp/human_touch_mcp.py` is an MCP server. It uses the Python standard library and speaks MCP over stdio. It supports revision 2026-07-28 (no handshake) and the older revisions (`initialize`).

The server has four read-only tools. Only `human_update_check` uses the network. It makes one HTTPS request to the GitHub releases API when you ask for it. It returns the installed version, the latest version and the release link. It sends nothing else. Claude Desktop does not update an extension, so reinstall the extension by hand. The server also gives the writing rules as a resource. It has no tool that needs consent, for example metadata removal. It has no prompt named `human`, so it adds no second command name. Do not add it to Claude Code. `/human` already does the same work there.

Add this to `claude_desktop_config.json`. On macOS the file is in `~/Library/Application Support/Claude/`. On Windows it is in `%APPDATA%\Claude\`. On Linux it is in `~/.config/Claude/`.

```json
{ "mcpServers": { "human-touch": { "command": "python3", "args": ["/ABSOLUTE/PATH/TO/.human-touch/mcp/human_touch_mcp.py"] } } }
```

On Windows, use `"command": "python"`. Write each backslash in the path as `\\`. Then restart the app. Gemini CLI uses the same `mcpServers` object in `~/.gemini/settings.json`.

You can also build `dist/human-touch.mcpb` with `python3 tools/build_packages.py`. Install it from the Extensions settings of Claude Desktop.

### Continuous integration

The workflow `.github/workflows/tests.yml` runs all tests on Ubuntu 24.04, macOS 15 on Intel and Windows, on every push. It uses Python 3.9, 3.10, 3.12 and 3.13. It also tests `install.ps1` on Windows. A separate workflow, `.github/workflows/tests-macos-arm-weekly.yml`, runs the same tests on macOS 15 on arm64 once a week, because GitHub often has no free macOS arm64 runner.

### Routes

| Route | Command | Update |
|---|---|---|
| Skill folder (installer above): Claude Code, Codex CLI and IDE, Gemini CLI | `/human` (`$human` in Codex) | The skill asks for consent, then runs `apply_update.py`. |
| MCP server: Claude Desktop, Cursor, LM Studio, Open WebUI with a proxy | tools | The tool `human_update_check` shows the new version. Run `git -C ~/.human-touch pull`, or install the new `human-touch.mcpb` again. |
| `human-skill.zip`, `human-touch.mcpb` | claude.ai or Claude Desktop | No self-update. Download the new file from the release page. |
| Text only: ChatGPT, Gemini app, Gems, Custom GPTs, local models | none | No update check exists. Copy the new text from `adapters/` and paste it again. |

### Move from the plugin route

Did you install HumanTouch as a Claude Code plugin (versions 2.4.0 to 2.5.1 or 3.2.0)? No plugin update reaches version 3.x. Run these two commands:

```sh
claude plugin uninstall human-touch@human-touch
sh ~/.human-touch/install.sh
```

If `~/.human-touch` does not exist, run the clone command from the Install section first. On Windows, run the PowerShell command from the Install section instead.

## Auto-update (skill form only)

This section applies to the skill form installed at `skills/human/`. The portable adapters have no update mechanism — see above.

Once installed, `/human` checks whether a newer version exists, and asks you, in your own language, before doing anything about it.

**How it works:** the first thing `/human` does is run `scripts/check_update.py`, which compares your installed version (`skills/human/VERSION`) against [the latest GitHub release](https://github.com/obywans/human-touch/releases/latest). To avoid hitting GitHub on every single use, it caches the result in `~/.cache/human-touch/update-state.json` and only checks again after about one hour.

If a newer version exists, the rewrite is delivered exactly as normal, and only afterward — never before, never in the middle — does `/human` add one line asking, in the language you wrote to it in, whether you want to update now. Nothing is applied unless you answer yes. If you do, `scripts/apply_update.py` runs and reports whether it actually succeeded; if you say no, or don't answer, nothing happens and it won't ask again that session.

**Old plugin and package installs.** For an old plugin install, the check prints the installed and the latest version. The skill tells you to move to the skill folder. See "Move from the plugin route". It never writes in the plugin folders. For a package install, the skill gives a notice and the link, and does not claim to update itself.

**What "update" means here:** only the files in `skills/human/` (mainly `SKILL.md` and `VERSION`) are replaced with the new release's versions. Nothing downloaded is ever executed as code — a copy-mode update downloads a release source archive from GitHub and copies specific files out of it; a git-mode update runs a fast-forward-only `git pull`-equivalent, which git itself refuses if your copy has local changes or has diverged.

**Safety, in order:**
- Every request goes to the fixed, hardcoded `github.com/obywans/human-touch` API endpoint — never a URL from a file, argument, or anything downloaded.
- If you installed via `git clone`/`ln -s`, it checks `git remote get-url origin` actually points at the official repo before touching anything. A fork is left alone, with instructions to update it yourself.
- If you installed via a plain copy (`cp -R`), it still works: version detection and the update itself use the files on disk, not git.
- Any uncommitted local edits to a git install stop the update — it will not overwrite your changes.
- Any problem at all (offline, GitHub down, a malformed response, a permission error, a fork, local edits) leaves every file exactly as it was and is reported as "could not update, here's why, and here's the manual command" — never a silent failure, never a partial write. `/human` itself is unaffected either way; the rewrite above still happened.
- `python3 scripts/apply_update.py --dry-run` shows what would happen without changing anything.
- If the history of the official repository was rewritten, a git install cannot fast-forward. The update stops and prints the recovery commands. It never runs them. Show them to the user. Keep a backup branch first: `git branch backup-before-rewrite && git reset --hard origin/main`.

**If you installed before 2.1.0 (1.3.1 or earlier):** your existing updater already points at "the latest GitHub release", so it will find and apply 2.1.0 the same way it always found releases — nothing extra to do. **If you installed 2.0.0 specifically**, that release shipped with no updater at all, so there is nothing on your disk to trigger the check; copy or symlink `skills/human` again from this repository to get it back.

**Wikipedia notice.** HumanTouch's patterns were informed by Wikipedia's "Signs of AI writing" page, read once, by hand, not kept in sync automatically. The same `check_update.py` run, using the same cache file and the same one-hour throttle, also asks Wikipedia's API for that page's current revision id — not its content — and compares it to the last one seen. If it changed, `/human` adds one line, in your language: that the source page changed, with its URL. That is the whole effect: a notice. Nothing is read from the page, nothing in `SKILL.md` changes on its own, and a person (currently: the maintainer) decides whether to look at the change, test anything worth incorporating against the existing cases, and publish it as a new version. Same fail-safe behavior as the code-update check: offline, Wikipedia down, or a malformed response just means no notice that time, and `/human` is unaffected either way.

## Usage

Type `/human` followed by the text where slash skills are supported, or ask the assistant directly to improve, edit safely around code, or review sources:

```text
/human hey! so i finally finished the report, it was kind of a nightmare but i think it turned out pretty good.
```

You can also pass a path to a text file. The assistant reads the whole file every time (never a remembered version) and shows the rewrite in the reply. It does not overwrite the file; if you ask for a file, it writes a new one next to the original:

```text
/human notes/draft-email.txt
```

With no text, `/human` asks for the text.

Ask for an explanation of the changes by adding it to the request, for example `/human please list what you changed: <text>`.

Choose a mode when useful:

- `/human code-safe rewrite: <text>` edits the prose while keeping code blocks, inline code, commands, identifiers, URLs, and configuration values unchanged.
- `/human source review: <draft and references>` checks claims against the references you provide and reports unsupported claims or citation gaps. It does not invent sources.
- `/human plain: <text>` rewrites for readers who will use machine translation or read the language as a second language: one idea per sentence, common literal words, no idioms, the same term for the same thing, acronyms spelled out once. It keeps the language; it is not a translation.

For copied material, HumanTouch can help you write an original explanation from your own understanding, retain quotations, and cite sources. It cannot make copied ideas original by rewording them.

On ChatGPT or Gemini, use the matching custom-instructions/Gem setup in Install. On local Qwen, keep the prompt in the system message. This does not automatically configure every app on your device.

## Technical modes: Clean, Metadata and Audit

Skill form only. These run Python scripts from `skills/human/scripts/` on your own machine. They need only Python 3.9 or newer and the standard library: nothing to install, no uploads. The only network use is the update check described below. They are written to be portable across macOS, Linux and Windows (use `py -3` or `python` where this page says `python3`) and handle text in any language and script; output is forced to UTF-8 so names and metadata in any language print correctly. The test suite has so far been run only on macOS with Python 3.15; Windows and Linux are untested. The only optional extra is `pdftotext` (poppler), used to extract PDF text. Without it, PDF cleaning is refused and nothing is written.

Ask in the assistant:

```text
/human clean notes.docx            # detect and remove invisible characters, new file notes.clean.docx
/human clean: <pasted text>        # same for pasted text
/human metadata photo.jpg          # inspect and explain; removal only after you say which blocks
```

or run the scripts yourself from `skills/human/`:

```bash
python3 scripts/text_clean.py scan  draft.txt            # report only
python3 scripts/text_clean.py clean draft.txt            # writes draft.clean.txt
python3 scripts/file_clean.py report.docx --scan         # what would change in a file
python3 scripts/file_clean.py report.docx                # writes report.clean.docx
python3 scripts/metadata_inspect.py inspect photo.jpg    # read-only
python3 scripts/metadata_inspect.py strip photo.jpg --only exif,xmp           # dry run: prints the plan
python3 scripts/metadata_inspect.py strip photo.jpg --only exif,xmp --confirm # writes photo.nometa.jpg
```

**What Clean does.** Removes zero-width characters, soft hyphens, blank filler characters, hidden Unicode tag characters and control characters; replaces odd spaces and line separators with plain ones; removes direction marks and controls in left-to-right text. It keeps what is legitimate in context and reports it as kept: joiners inside emoji sequences and Persian or Indic scripts, direction marks inside right-to-left text, and the non-breaking spaces of French typography and digit grouping. After every run it proves that the visible characters are identical to the original and stops without writing if they are not. Code (fenced blocks and inline code in Markdown; `<pre>`, `<code>`, `<script>`, `<style>`, tags, attributes and comments in HTML) is never modified, and hidden characters found there are reported.

**File support, as actually implemented:**

| Format | Clean | Metadata inspect | Metadata strip |
|---|---|---|---|
| TXT, Markdown | yes (new file; Markdown code protected) | n/a (no embedded fields) | n/a |
| HTML | text nodes only, rest byte-identical | `<meta>`, author link, comments | meta-identity, meta-software, meta-social (whole `<meta>` tags; all other bytes stay the same) |
| DOCX | text runs of body, headers, footers, notes, comments; other package parts copied unchanged; refused if signed | core/app/custom properties, reviewer names | people, organization, descriptive fields (whole blocks) |
| XLSX, PPTX | no | same property parser | same |
| PDF | text extracted with `pdftotext` to a new `.txt` (layout lost, PDF not rewritten) | Info dictionary, XMP, signatures, revisions | info, xmp (new copy, same length; refused for encrypted files) |
| JPEG | no text layer | EXIF (incl. GPS and serials), XMP, IPTC, comments, C2PA marker | exif, xmp, iptc, comment (keeps pixels, colour profile and orientation) |
| PNG | no text layer | text chunks, XMP, EXIF, timestamp, C2PA marker | text, exif, time |
| EPUB | no | OPF creator, contributor, publisher, rights, source, dates, tool values | creator, publisher, rights, software, dates (the title, language and identifier stay; other ZIP parts stay the same) |
| MP3 | no | ID3v2 frames, ID3v1 tag | id3v2, id3v1 (the audio frames stay the same) |
| MP4, M4A, MOV | no | `udta`, `ilst`, `moov/meta`, `uuid` atoms, C2PA atom | udta (the atom becomes `free`; sizes and offsets stay the same) |
| WebP | no | EXIF, XMP, C2PA marker | no |
| AVIF, HEIC | no | XMP packet, EXIF header and C2PA marker (marker search only) | no |
| SVG | no | generator comments, Inkscape version, Dublin Core fields, XMP | no |
| ODT, ODS, ODP, ODG | no | `meta.xml` fields, user-defined properties, signature parts | no |
| Anything else | refused | marker search only (proves nothing about absence) | no |

**Rules the scripts enforce.** The original is never modified or overwritten, and an existing output file is never replaced. `strip` is a dry run unless `--confirm` is given. C2PA content credentials and digital signatures are only detected, never validated and never removed; a file that has them is not stripped unless you add `--break-provenance`, and even then the credentials stay in the file and simply stop validating. This is for legitimate cleaning and privacy, not for disguising where content came from, and it says nothing about AI detectors.

**Limits.** Metadata inspection reports only what it parsed, and every report lists what was not checked (for example vendor MakerNote contents, images embedded inside documents, objects inside compressed PDF streams, signature validity). For a PDF, the report says: page content, embedded images, fonts and objects inside compressed object streams are not changed or checked. A clean report does not prove that a file has no hidden marks. Images are not OCR'd. Tracked-change author names in DOCX are reported but not rewritten. For MP4 files, the tool reports the fields in `moov/meta` (for example iPhone make, model and location) but it does not remove them. Blocks are removed whole, so a copyright line stored in them goes too.

## What the skill changes

- **Punctuation:** replaces em dashes and stacked punctuation where a comma, period, colon, or parenthesis reads better. It keeps dashes that are part of the author's style or that mark ranges.
- **Filler and openers:** removes phrases such as "In today's world", "It's important to note", and "Let's dive in".
- **Sequencing and transitions:** removes "Firstly / Secondly / Finally" and stacks of "Moreover / Furthermore / Additionally", unless the logic needs one.
- **Conclusions:** replaces a restatement of the introduction with a concrete point, or removes it.
- **Structure:** removes headings, bullets, and bold from short text where a paragraph works better.
- **Vocabulary:** replaces inflated words ("crucial", "pivotal", "robust", "seamless", "leverage", "delve") with plainer ones, and removes repeated adjectives and adverbs.
- **Rhythm:** varies sentence and paragraph length in line with the content.
- **Register:** adapts to context instead of using one style for everything. A WhatsApp message, an email, a business proposal, technical documentation, a social post, personal writing and a long-form article each get different treatment; see the context table in `skills/human/SKILL.md`.
- **Voice:** keeps the author's person, sentence habits and any phrase that is clearly theirs, instead of replacing it with one generic "human" voice.

It keeps the source language and regional spelling. It translates only when you ask for a translation, for example `/human translate to Romanian: <text>`.

Supported: English, Spanish, French and Romanian (Spanish, French and Romanian each have their own extra language-specific notes; English uses the general rules directly). Other languages get the general rules only.

See [`examples/before-after.md`](examples/before-after.md) for five before/after outputs, and [`examples/evaluation.md`](examples/evaluation.md) for nine more that cover chat, social, technical, business and personal writing across four languages, each with what should change and what must not.

## What it does NOT guarantee

- It does not guarantee that the output is free of AI-generated traces, and it does not guarantee any result from any AI-detection system.
- It does not check facts. It keeps the facts that are in the input, and it does not verify them.
- It does not add evidence. If a claim is vague, the rewrite stays vague, and the `Notes:` line tells you so.
- It does not replace your judgment about the text. Read the rewrite before you send it.

## Limitations

- Output depends on the underlying model and changes from run to run. The recorded examples show one run.
- Tested on English, Spanish, French and Romanian. Other languages may work, but they are not covered by the tests. The French and Romanian notes have not been reviewed by a native speaker.
- It cannot learn your personal voice from a few sentences. Each rewrite follows the register of the text you give it.
- It can remove a hedge or a qualifier that you meant. Check the rewrite where precision matters, such as legal, medical, or financial text.
- It does not know your audience unless the text tells it.
- Plain mode makes a text easier for translation tools to handle. It cannot control how a given tool translates a sentence, so check important translations.
- It can make a text's rhythm more uniform, not less, in some runs. `tests/style_report.py` on the recorded 1.1.0 outputs shows a few cases where sentence-length variety went down after rewriting, which is the opposite of the "allow short, medium and long sentences" rule. This is a known limitation, not something the checker catches.
- The "always on" instructions in `docs/always-on.md` are guidance the assistant follows, not a guarantee. Check important texts before you send them, the same as with `/human` itself.

## Tests

The tests check the behavior that matters: keeping the facts and the language, and removing the patterns. They do not measure how natural the text sounds, because that needs a human reader.

```bash
python3 tests/check_outputs.py tests/recorded   # rewritten outputs: expect 21/21 pass
python3 tests/check_outputs.py tests/inputs     # original texts: expect failures where patterns exist
python3 tests/style_report.py                   # coarse report on sentence rhythm and voice convergence
python3 tests/test_update.py                    # auto-update logic: expect all tests to pass, no network used
python3 tests/test_check_outputs.py             # checker regression tests (Unicode normalization, clean failures)
python3 tests/test_style_report.py              # style_report.py regression test (empty vs. missing recorded file)
python3 tests/test_text_clean.py                # Text Cleaner: Unicode categories, context rules, many languages, CLI
python3 tests/test_file_clean.py                # File Cleaner: TXT/MD/HTML/DOCX/PDF, refusals, no overwrite
python3 tests/test_metadata.py                  # Metadata Inspector: EXIF/XMP/PNG/Office/PDF, consent gate, C2PA preserved
python3 tests/test_pdf_strip.py                # PDF metadata removal: Info, XMP, revisions, refusals, same length
python3 tests/test_real_structures.py          # JPEG, PNG and DOCX removal on real structures, exit codes 0, 1 and 2
python3 tests/test_media_strip.py              # EPUB, HTML, MP3 and MP4/M4A: inspect, strip, refusals, byte checks
python3 tests/make_examples.py --check          # examples page matches the recorded outputs
```

- Run `python3 -m unittest discover -s tests -q` to run all unit tests. The suite has 283 tests (counted on 2026-12-17 with version 3.6.1): 238 before 3.2.0, 18 from 3.2.0, one fewer in 3.2.1, 24 more up to 3.5.0, one more in 3.5.5 three more in 3.6.0 and none in 3.6.1. The 3.0.0 text said 195 tests; the real number was 196.
- `tests/inputs/` holds twenty-one representative texts: the ten from before, plus technical documentation, a social post, a WhatsApp message, a business proposal, a personal message, and a second technical text, across English, Spanish, French and Romanian. Five more (17 to 21) were added in 2.3.0 for failures reported for similar tools: numbers with their units and logic words, warning symbols, Spanish quotation marks, a Romanian honorific with an ambiguous first name, and Plain mode.
- `tests/recorded/` holds the outputs of `/human` on those inputs, one run per case. Cases 05 and 17 to 21 were recorded with 2.3.0, the others with earlier versions.
- `tests/expectations.json` lists, for each case, every claim of the source as a group of accepted forms (a claim survives if any form is present), the facts that must survive word for word, and the phrases that must not appear.
- `tests/check_outputs.py` checks each output against those expectations. It ignores the `Notes:` line.
- `tests/make_examples.py` builds `examples/before-after.md` from the first five cases, so the page shows the recorded text; `--check` fails if the page is out of date.
- `tests/style_report.py` reports sentence-length patterns per case, and whether the outputs are, on average, more similar to each other than the inputs were. That is the closest thing here to checking "does everything end up sounding like the same person", and it is a coarse proxy, not a validated measure.
- `tests/test_update.py` tests the auto-update system (see "Auto-update" above) against: the installed version equal to or behind the latest, GitHub being unreachable, GitHub returning something unusable, a failed update leaving files untouched, a git install from an official remote vs. a fork, a plain copy install, a symlinked install, a symlinked *individual file* being refused rather than silently replaced, and recovery after a failed attempt. Every network call is mocked, so it runs offline and never touches the real GitHub API.
- `tests/test_check_outputs.py` and `tests/test_style_report.py` are regression tests for the test tooling itself, added after a review found real bugs in it (Unicode NFC/NFD handling in the checker; an empty recorded file being treated as real data in the style report).

- `tests/test_pdf_strip.py` tests PDF metadata removal. It uses a PDF with nested parentheses, a hexadecimal string, an XMP packet and two revisions. It checks that the file length, the `startxref` value and the page stream do not change. It checks that an encrypted file and a compressed Info dictionary are refused. It checks that a signed file needs `--break-provenance`.
- `tests/test_media_strip.py` tests EPUB, HTML, MP3 and MP4/M4A. It builds each file in memory. It checks that these items stay the same:
  - the parts of an EPUB file
  - the bytes of an HTML file
  - the audio frames of an MP3 file
  - the sizes and `stco` values of an MP4 file

  It also checks that the tool refuses damaged, encrypted and unsafe files.
- `tests/test_real_structures.py` tests JPEG, PNG and DOCX removal on files with all the metadata blocks. It checks that the image data stays the same and that a DOCX comment part stays. It checks the exit codes.
- `tests/test_text_clean.py`, `tests/test_file_clean.py` and `tests/test_metadata.py` test the technical modes. Sample files (JPEG with EXIF/GPS/XMP/IPTC/C2PA, PNG, DOCX, PDF) are assembled in memory by `tests/_fixtures.py`, so no binary files are stored. The PDF extraction test is skipped when `pdftotext` is not installed. They cover: each invisible-character category; the context rules that keep legitimate characters; a randomized check that visible text never changes; protected code; thirteen languages and scripts; Unicode and spaced file paths; DOCX packages staying byte-identical outside the text; the consent gate; C2PA and signatures preserved; image data, colour profile and orientation preserved; honest "not checked" reporting; and clean failures on corrupt, truncated, oversized or unsupported input.

The checker verifies the claims and facts it was told to look for. It does not read the whole text on its own, so a dropped claim is caught only if it is listed. It does not judge quality, and a passing result does not mean a text is good. Read the output yourself.

## Credits

HumanTouch is written by Obywans and Leonardo.

Contact: obywans@gmail.com

The Audit mode incorporates and adapts detection tables and rules from **Watermarks Remover** by **Guillaume Meyer** and contributors, MIT licence: https://github.com/guillaumemeyer/watermarks-remover. HumanTouch is not the author of that work; it adapts the detection part so that one plugin covers writing, cleaning, metadata and audit.

Since 3.4.0, the lists of AI-tool names and AI labels come from the same project and from its fork **claude-watermark-remover** by **haidrrrry** and contributors, MIT licence: https://github.com/haidrrrry/claude-watermark-remover. Thank you to both authors. HumanTouch uses the detection part only. The full notices and the list of what was taken, changed and left out are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Repository layout

```text
plugin.json                       portable ChatGPT/Codex plugin manifest
mcp/human_touch_mcp.py            MCP server (stdio, read-only tools)
tools/build_packages.py           builds dist/human-skill.zip and dist/human-touch.mcpb
install.sh, install.ps1           installers for macOS/Linux and Windows
.github/workflows/tests.yml       tests on Ubuntu, macOS (Intel), Windows
.github/workflows/tests-macos-arm-weekly.yml   weekly tests on macOS arm64
skills/human/SKILL.md             the slash-command skill
skills/human/VERSION              local package version, read by the update scripts
skills/human/scripts/             MODOS_TECNICOS.md and ACTUALIZAR.md (read on demand); check_update.py, apply_update.py, _update_lib.py (updater); text_clean.py, file_clean.py,
                                  metadata_inspect.py, watermark_audit.py with their libraries _clean_lib.py, _meta_lib.py, _audit_lib.py (skill form only)
adapters/                         shared prompt, ChatGPT, Gemini, and local Qwen instructions (no update mechanism)
docs/always-on.md                 instructions block to apply the same rules every reply, in a session or project
examples/before-after.md          before and after outputs
examples/evaluation.md            nine cases with what should and must not change
tests/                            inputs, recorded outputs, expectations, checker, examples-page generator, style report, update tests, technical-mode tests
README.md, CHANGELOG.md, LICENSE, THIRD_PARTY_NOTICES.md, .gitignore
```

## License

MIT. See [LICENSE](LICENSE). Third-party code: see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
