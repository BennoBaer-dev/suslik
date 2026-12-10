# Changelog

All notable, user-visible changes to suslik. Internal steps between releases are
never pushed to GHCR; they ship bundled with the next release (each release entry
says which steps it bundles). This file keeps the last five releases; the full record lives in the
[GitHub releases](https://github.com/BennoBaer-dev/suslik/releases) and the git history.

## 0.1.1.123 (2026-12-10)

Test release. Person recognition stays a preview.

- **Vision removed**: the recognition path through an AI image model is gone completely; it was already switched off. Its pages, settings and notifications no longer exist; stored values stay unused.
- **Menu with six main items**: the main bar now shows Activity, People, Live, Frigate, Configuration and System. Faces, Face learning run and the body pages are tabs under People; Unknown is under Activity.
- **Clean up now**: the button on the Disk space card of the System page empties the trash and deletes all face learning runs with the faces you did not adopt, plus cached clips that nothing needs right now. Your references stay; videos of past events can no longer be played in suslik afterwards.
- **What uses the space**: below the button, a table shows how much space clips, reference data, the trash and learning runs take up. It is measured at every start, every day at 06:00 and after each clean-up.
- **Less load with many events**: suslik now checks whether a pass is already confirmed by a face using the most recently added lines of the event record instead of the whole record. The result is the same; the work is much smaller.
- **Person count at fetch time**: suslik now asks Frigate how many people are in a live event right when it fetches the clip. The analysis no longer has to ask on its own.
- **Events without a clip**: if Frigate delivers no clip for an event, for example after an outage, this no longer counts as a failed analysis, so suslik no longer restarts its analysis needlessly.

## 0.1.1.120 (2026-12-06)

Test release. Person recognition stays a preview.

- **Person recognition**: during a backlog, events now wait up to 24 hours instead of staying without a body name. The Backlog tile on System stats shows how many are waiting.
- **Translations**: changes in all six languages. Thanks to the contributor who sent them (pull request #47).
- **CPU threads**: suslik no longer measures the thread count at startup; on every start it uses the cores the container is allowed to use. The `cpu_threads` setting now applies everywhere; for a Proxmox LXC with only a CPU limit, see the note in the Proxmox guide (`docs/proxmox.md`).

## 0.1.1.117 (2026-11-27)

Test release. Person recognition stays a preview.

- **Clip loading during a backlog**: when events pile up, the dispatcher first fetches the clips whose recording wait (`clip_aufnahme_deckel_s`) has run out, without asking Frigate again, and starts the next fetch as soon as one finishes. During a backlog, new events and their alerts can therefore come a little later, and a clip fetched without the check carries no note in its record. `vorlauf_parallel` now allows up to 6 parallel fetches; the default stays 2.
- **Interface texts** (pull request #47, thanks to the contributor): many texts are shorter or clearer, in all six languages. Three texts that described the program wrongly are corrected (export to Frigate, support access, the night cell on the presence page). "Read me first" is now "Help & docs", the menu area "Person" is now "Body recognition", the Frigate login shows labels, and the parked Vision card says "Parked". The new Spanish, Finnish, French and Italian texts have not yet been proofread by native speakers.
- **Documentation**: the start page on GitHub was rewritten, and wrong or outdated statements in the documentation were corrected.

## 0.1.1.116 (2026-11-26)

Test release. Person recognition stays a preview.

- **Stranger alert** (`fremd_verdacht`): suslik now raises it only when a face at least 100 pixels wide also passes the recognition checks (head pose, image quality, second look). Until now any detection not marked as a false detection was enough, so grass, leaves or the back of a head could trigger the alert. A stranger whose face is only seen turned away or blurred no longer triggers it.

## 0.1.1.115 (2026-11-26)

Test release. Person recognition stays a preview.

- **Important, retention:** suslik now keeps its own event data for 14 days by default instead of 60 (`aufbewahrung_tage`). At the first start of this version, every installation without its own value deletes event folders without ground truth that are older than 14 days for good; the monthly archive of the event record, the pieces of the unknown queue and the log of names written to Frigate go to the trash after 14 days. You now set the value on the **Advanced** page (whole days from 1); folders deleted at the first start do not come back.
- **Person recognition:** the body check now compares every frame along a person's track (three per second, between the first and the last point Frigate has for them) instead of at most three images, so it names the person more often.
- **Settings:** every settings page has the same save bar; it shows whether something is unsaved and warns before you leave the page with unsaved changes. You can now set the body threshold right in the **Body recognition** card on the **Recognition** page. On **Body images**, images that are too similar to another person have a red frame, and a link leads to the threshold.
- **Small fixes from reported issues** (pull request #46): when Pushover rejects a message, the log, the pause notice and the channel test now show Pushover's own reason (for example "application token is invalid") instead of only "HTTP Error 400". When the hardware decoder of a live watcher delivers no frame, suslik falls back to decoding on the CPU and says so, instead of failing the source test.
