# A second brain that Claude reads first

A personal knowledge base built with [Obsidian](https://obsidian.md) and [Claude](https://claude.com/claude-code). I save what I learn in my own words. When I ask Claude for help, it searches my notes first, by tag, and only then uses anything else.

> **Everything in `sample-vault/` is invented:** the sources, the authors, the thoughts and the links. No real notes are included. This repo shows the architecture, not my vault.

## The idea

Most notes are written once and never opened again. An AI assistant has the opposite problem: it knows a lot, but nothing about what *I* have read or concluded.

This setup joins the two. Obsidian holds the notes as plain text files. Claude has two jobs:

1. **Saving:** it helps me turn a source into a note, but the thinking has to be mine.
2. **Looking up:** before each new task, it checks what I already know.

So everything I write becomes part of the base that later answers start from.

## How it fits together

```mermaid
flowchart LR
    S["Article, book,<br/>video or thought"] --> K["second-brain skill"]
    Me["My own words"] --> K
    K --> V[("Obsidian vault<br/>plain text notes")]
    Q["New task"] --> C["Claude"]
    V -->|"1. my notes, found by tag"| C
    W["Files, web,<br/>general knowledge"] -->|"2. everything else"| C
    C --> A["Answer that shows<br/>which notes it used"]
    A -.->|"worth keeping"| K
```

| Part | What it does | Where to look |
| --- | --- | --- |
| Vault | Stores the notes in six folders | [`sample-vault/`](sample-vault) |
| Skill | Tells Claude how to save a source | [`SKILL.md`](plugin/skills/second-brain/SKILL.md) |
| Standing rules | Tell Claude to check the vault before each new task | [`CLAUDE.example.md`](claude/CLAUDE.example.md) |
| Checker | Finds broken links, missing tags and split sources | [`check_vault.py`](scripts/check_vault.py) |

There is no database, server or embedding model. The "code" that runs the system is mostly plain-English instructions.

## Looking something up: my notes come first

```mermaid
flowchart TD
    T["I give Claude a new task"] --> N["Read the file names:<br/>sources, tags, indexes, main notes"]
    N --> G["Pick the tags that fit"]
    G --> F["Search main notes for those tags<br/>and read the matches"]
    F --> O["Open other notes<br/>whose titles fit"]
    O --> D{"Anything useful?"}
    D -->|Yes| B["Start from my notes:<br/>what each adds, gaps, contradictions"]
    D -->|No| X["Say: no matching notes"]
    B --> R["Only then use other sources"]
    X --> R
    R --> Z["Answer"]
```

Every answer to a new task opens with a short "Second brain" section. It names the notes used, says what they don't cover, and shows both sides when something contradicts them. I can see what came from me and what didn't.

[A day with the system](docs/day-to-day.md) follows one example from start to finish.

## Saving something new

```mermaid
sequenceDiagram
    participant Me
    participant Claude
    participant Vault
    Me->>Claude: Here is a source
    Claude->>Claude: Read all of it
    Claude->>Vault: Look for related notes
    Claude->>Me: Main ideas and two or three questions
    Note over Me,Claude: Nothing is saved until I answer
    Me->>Claude: My thoughts, in my own words
    Claude->>Vault: Source note, main note and tags
    Claude->>Me: What was saved, and any clashes
```

If I share my thoughts along with the source, Claude skips the questions. The pause is there for a reason: if I can't put an idea into words, I haven't understood it yet.

### What a main note looks like

```markdown
Tags: [[community]] [[maintenance]]

## Shared work needs a name on it

My own words, exactly as I wrote them.

---

The raw material from the source, with pages or minutes.

## References

Source: [[Who Waters the Garden - B. Sample]]
Similar notes: [[Small repairs beat big rebuilds]]
```

The `---` does a lot of work. Above it is what I think. Below it is what the source says. Claude never mixes the two, never corrects my words quietly, and tells me when they clash.

## Why it compounds

A folder of files grows by one with each file. A linked vault gains more than that, because each new note can connect to every note before it:

| Main notes | Possible links between pairs |
| --- | --- |
| 10 | 45 |
| 100 | 4,950 |
| 1,000 | 499,500 |

Only a few of those links will ever be useful, and the table is a ceiling, not a result I have measured. The direction is what matters. A note on bridges can help with a question about gardens, because both carry the same tag. Each note makes the next lookup richer, and each good answer can become a new note.

## The six folders

| Folder | What goes in it |
| --- | --- |
| `1 - Rough Notes` | Quick thoughts not worked on yet |
| `2 - Source Material` | One raw note per source, written by Claude |
| `3 - Tags` | One empty note per tag |
| `4 - Indexes` | Tags that grew big enough to need a contents page |
| `5 - Templates` | The blank form for main notes |
| `6 - Main Notes` | My ideas, one note per source |

## How it was built

1. **The vault came first.** Six folders, one template, and a rule to keep it simple.
2. **The saving process became a skill,** so each source is handled the same way in any chat.
3. **The lookup became a standing rule,** so I don't have to remember to ask for it.
4. **Then real use changed the design.** The first version made one main note per idea, which split a single book across many small notes. I moved to one main note per source and merged 16 notes into 5. A script checked that every passage survived, links were redirected to the exact section, and the originals were removed only after that.

[Design decisions](docs/design-decisions.md) covers the trade-offs, including what this setup does badly.

## Try it

1. Open `sample-vault` as a vault in Obsidian.
2. Copy the section in `claude/CLAUDE.example.md` into your own `CLAUDE.md`, and set the path.
3. In `plugin/skills/second-brain/SKILL.md`, set the path and the vault name.
4. Install the skill by copying `plugin/skills/second-brain` into `~/.claude/skills/`.
5. Ask Claude: "Help me plan the upkeep of a shared workshop."

To check a vault (Python 3, nothing to install):

```bash
python3 scripts/check_vault.py sample-vault
```

## Credit

The folder layout, tags as empty notes, and indexes come from Odysseas's video [Obsidian: The King of Learning Tools](https://youtu.be/hSTy_BInQs8). The Claude side was added on top: the saving skill, the vault-first lookup, the split between my words and the source, and one note per source.

Built with Claude. Released under the [MIT licence](LICENSE).
