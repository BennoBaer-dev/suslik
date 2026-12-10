# Learning people from your own recordings

suslik does not want photo uploads. It learns the people around your property from the
footage your cameras already recorded, and it asks you to name a person **once** instead
of labeling image after image.

There are two ways in, and they complement each other:

- The **learning run** described here works through your event history in one go. Use it
  when you set suslik up, or whenever you want to catch up on people it has been unsure
  about. This is the guided path.
- The **day-to-day path**: faces suslik doesn't know are grouped automatically after every
  walk-through, and suggestions for people it already knows are searched when you ask for
  them. That one is described in [usage.md](usage.md#enrollment-teaching-suslik-a-person).

## What a learning run does

Open **People → Face learning run**. The wizard walks through five phases, and the page
keeps updating while it works — you can close the browser, a run survives restarts and
resumes where it stopped.

**1. Preparation.** suslik measures the analysis speed of *this* machine and estimates how
long the run will take and how much video it needs to pull from Frigate. The estimate is
measured, not guessed; before the first measurement it says so.

**2. Harvest.** It walks the person events you selected and collects the usable faces from
each one — sharp enough, large enough, facing the camera enough. Detections that are not
really faces (foliage, a wheel arch, a light pattern) are filtered out here.

Start small. The wizard has a field for how many events to work through, and roughly **50
events** is a good first run: it finishes quickly and shows you whether the result looks
sensible. Widen it afterwards.

**3. Grouping.** The harvested faces are clustered into **anchors** — one anchor is one
recurring person, gathered across cameras and days. This is the step that turns "hundreds
of face crops" into "seven people who keep showing up".

**4. Naming.** Groups that clearly belong to someone you already named are named by the run
itself; the rest is your step. The anchor overview helps you
triage: unnamed clusters carry a **"looks like: X"** badge when their face matches someone
you already named, and clusters that a newer run re-harvested identically are dimmed with a
*"same cluster as …"* note so you only name the newest one. Open an anchor cluster: suslik
sorts its faces by perspective (facing the camera, looking left, looking right) and marks
the ones it recommends as references. Two buttons — **Select all recommended** and
**Deselect all** — do the bulk work; you can still add or remove single images. Then give
the cluster a name, either a new one or an existing person.

The recommendation is not arbitrary. Near-identical crops of the same moment are dropped,
because ten copies of one pose teach nothing, and a limited number per perspective is kept
so that a person is represented from several angles rather than fifty times from the front.

**5. Adoption.** With **Adopt into recognition** the selected faces become reference images
for that person. suslik checks them against the references it already has, so the same face
does not land twice, and the adoption is all-or-nothing: either the whole set lands or
nothing changes. Afterwards the cluster is marked as adopted and becomes read-only.

## What you should expect

A learning run does not make suslik perfect at recognizing everyone. It gives it a solid,
varied set of reference faces per person, which is the single biggest lever on recognition
quality. Faces recorded at night under infrared illumination are the known weak spot — the
recognition models are trained on colour images, so a purely infrared reference is worth
less than a daylight one.

Two phases are listed in the wizard but not active: side views and a full-body stock. Body
images for person recognition are learned separately, see [person-recognition.md](person-recognition.md).

## Settings worth knowing

These are on the **Advanced** page in the **Configuration** menu. The defaults are deliberate starting
values; if a run does not feel right, this is where you tune it, one value at a time.

| Key | What it does |
|---|---|
| `benennung_k_je_bin` | how many recommended images are kept per perspective |
| `benennung_yaw_grenze` | beyond this angle a face counts as looking left or right |
| `benennung_dup_sim` | similarity at or above which two crops count as near-identical |
| `benennung_vorschlag_schwelle` | threshold for the "looks like X" suggestion — used during naming AND for the badge on the anchor overview |
| `anker_k_min` | minimum number of faces before a cluster becomes an anchor |
| `clip_download_parallel` | how many event clips are fetched from Frigate at the same time (default 2) |

**If a run stalls with "Frigate not answering":** that message is honest — the events are
*not* booked as failed, a later run picks them up. What usually causes it is not suslik
losing the connection but Frigate itself going quiet while several clips are streaming out
of it at once. That is why the downloads are capped (`clip_download_parallel`, default 2)
while the analysis keeps running on all of its slots: once a clip is here, Frigate is out of
the picture. On a fast local link with small clips you can raise the cap; behind a slow line,
with 4K recordings or with several live streams running, leave it at 1-2. While a run is
waiting, the progress block says so (`waiting for: clip download (2 in flight)` or
`waiting for: Frigate to recover`) instead of just standing still. Waiting has a cap of its
own (the same number of seconds as `clip_erzeugung_deckel_s`): an event that does not get a
download slot within it stays **unbooked** and a later run fetches it — it is never recorded
as a failure, and the log says so (`waited at the clip download gate up to the cap (300s) —
event NOT booked, a later run retries it`).

If a run produced anchors that mix two people, or split one person into three clusters,
that is a threshold question rather than a bug — the anchor page shows the margin for each
cluster, and clusters with a weak margin are flagged for review.

## Aborting, and runs that stop by themselves

**Abort run** ends a run for good: the state is removed and the material harvested so far
moves to the trash folder inside the run directory. That is the only way a run counts as
aborted — suslik writes an explicit abort mark before it clears anything, so nothing else
can be mistaken for your click.

A run can also stop *without* you: the harvest thread hits an error, Frigate stays quiet for
too long, or the run state file becomes unreachable. In that case the run does not silently
keep claiming to be running. It stops visibly and the run page says
**interrupted after 29 of 672: <reason>**, with a **Resume run** button next to Abort. The
same holds while a run is still *preparing* its event list — an interruption there is
visible too, and resuming continues from it.
Resuming picks up where it left off — events that were already harvested are skipped, so
nothing is done twice, and the counters shown next to the reason are the ones from this
stop, not from an earlier one. If the cause looked like infrastructure rather than a real
failure, suslik retries once on its own after a minute; after that it waits for you. That
one automatic retry survives a service restart in between, and it becomes available again
once the run has made real progress — so a long night run is not stranded by two unrelated
hiccups hours apart.

If Abort cannot read the run state at that moment, it says so and changes nothing, rather
than reporting a removal that did not happen.

One case is worth naming, because it is a property of your storage rather than of suslik:
on some file systems renaming a file is not atomic, so a file can briefly appear to be
missing even though nothing deleted it. suslik re-checks three times before it believes it
and writes one line into the log:
`run state file missing for a moment (1/3) — continuing (non-atomic rename on this
filesystem?)`. The first three incidents are logged one by one, after that only every
hundredth with a running total, and the run ends with a single line naming how often it
happened — otherwise that one message would push everything else out of the log you need
for support. If you see it at all, your data volume is on such a file system — the startup
log names it in the first step (`data_dir=/data (writable, ext4)`). Runs still work; a local
disk or a bind mount is simply the quieter place for the data volume.

## Where the data lives

Everything a run produces stays in your data volume: the harvested crops, the anchors, and
a protocol of what was adopted when. Nothing is uploaded anywhere, and Frigate is only ever
read from — unless you deliberately switch on the reference export, which writes your
reference images back into Frigate's own face library over its HTTP API.

## Recordings that Frigate no longer has

A learning run normally works through Frigate's events. If your recordings have already
fallen out of Frigate's retention, or you moved to a new Frigate instance, or the footage
comes from somewhere else entirely, you can hand suslik the video files directly.

Put the files into the `import` folder of your data volume, then start a run against that
folder:

```bash
curl -X POST http://<your-suslik>:8199/lernlauf_start \
  -H 'Content-Type: application/json' \
  -d '{"dateien":"/data/import"}'
```

Everything after that is a normal learning run: the same harvest, the same grouping, the
same naming, the same adoption into recognition. There is no separate path and no second
set of rules.

A few things worth knowing:

- **Nothing is uploaded.** Only the path travels to suslik, the video itself never goes
  through your browser.
- **The recording time matters.** suslik reads it from the video file and uses it to
  decide which clips belong to the same pass over your property. If a file carries no
  creation time, suslik falls back to the file date and says so in the log.
- **Imported clips are kept.** The normal cache cleanup would remove them after a couple
  of days, but a file you fed in yourself cannot be fetched again, so it is marked and
  stays until you delete the run or press **Clean up now** on the System page. That
  button deletes it unless an analysis is reading it right then, even while its run is
  still open. Your source file stays; if a run still needs the clip, start it again from
  your files.
- **The camera name** is taken from the file name. Name your files accordingly if the
  name should look right in groups and messages.
- Files that are not readable video are skipped and counted, they do not stop the run.

There is deliberately no button for this in the interface. It is a rare case, and the
interface is busy enough already.
