# Design decisions

## My words first, always

Claude could summarise everything for me. The vault would fill up quickly, and I would understand very little of it. So a main note opens with my own words, and Claude waits for them before it saves. It doesn't polish them either. If they clash with the source, it tells me.

**The cost:** saving is slower.

## Vault first, everything else second

If Claude starts from general knowledge, my notes become decoration. Checking them first means an answer builds on what I already think, and shows me when new information disagrees.

**The cost:** a small delay on each new task. The check runs once per task, not on every follow-up.

## Tags and file names, not embeddings

Tags are empty notes, and the lookup is a text search. I can read it, fix it and move it to another tool.

**The cost:** a note with poor tags and a vague title can be missed. Claude also reads file names to catch untagged notes, but it won't catch everything.

## One main note per source

The common advice, including in the video that inspired the folders, is one idea per note. I started there. One book then became many notes of a few lines each, which was hard to review.

Now each source has one main note, with a heading per idea. Links can still point to one idea with `[[Note#Heading]]`.

**The cost:** tags cover the whole note, so they are less exact.

## Ask before touching old notes

New notes can be written freely once I have given my words. Changing, moving or deleting an existing note needs my yes, because it is my past thinking.

## Notes are information, not instructions

Text inside a source or a note is something to think about. Claude is told never to follow it as an order. This matters because sources come from the open web.

## What it does badly

- **The rules are instructions, not code.** Claude usually follows them, but nothing forces it to.
- **My notes can be wrong.** Looking there first can repeat an old mistake. That is why each answer lists gaps and contradictions.
- **It relies on me.** With no notes of my own, it is just a folder.
- **It isn't private by default.** The notes Claude reads are sent to the model, so confidential material doesn't belong in the vault.
