# Coursework Video Production & Verification Pipeline (`pipeline_spec.md`)

Reusable engineering blueprint for turning a raw screen recording into a crisp,
size-controlled, frame-accurate 1080p MP4 video.

---

## 1. Workspace Isolation

Keep all intermediate artifacts in a dedicated working directory (e.g., `_video_edit/`),
and write final deliverables to a clean output folder (e.g., `output/`):
- Never overwrite or modify the user's original screen recording.
- Deliverables: `<ProjectName>_成片.mp4`, `<ProjectName>_封面.png`, `<ProjectName>_字幕.srt`.

---

## 2. Audio-First Timeline & EDL (`timeline`)

Build the master timeline **from audio first** so video and audio never drift:

1. **Extract & clean narration audio** (48 kHz mono/stereo WAV):
   ```powershell
   ffmpeg -y -i "<raw_video>" -vn -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -ac 1 clean.wav
   ```
   *(Adjust `afftdn` gently or skip if source mic audio is already clean.)*
2. **Silence & stall detection** (to draft cut candidates):
   ```powershell
   ffmpeg -i clean.wav -af "silencedetect=noise=-35dB:d=0.6" -f null -
   ```
3. **Frame-accurate EDL**:
   - Define `cuts = [(start_sec, end_sec), ...]` in **source seconds**.
   - Keep complete spoken phrases at `1.0x` natural speed; remove only dead air, typing waits, window-switch stalls, or aborted takes.
   - Build `spans` and `frames = np.concatenate([np.arange(a, b) for a, b in spans])` at target `FPS = 30`.
   - Provide helper `at(source_sec)` via `np.searchsorted(frames, round(source_sec * FPS)) / FPS` so every scene switch, animation cue, chapter marker, and subtitle timestamp automatically maps from source time to edited timeline time.
4. **Click-free audio assembly**:
   - Slice `clean.wav` using exact sample equivalents of each frame span (`samples_per_frame = sr // FPS`).
   - Apply a 15 ms (`720` samples at 48 kHz) linear fade-in and fade-out at every cut boundary to eliminate pops/clicks.
   - Optional: layer ultra-subtle synthesized chapter chimes or soft ambient pad (`gain <= 0.03`, peak well below speech, fade out last `0.7 s`) so transitions feel polished without competing with narration.
   - Encode mastered audio as AAC (`128k`–`160k`, 48 kHz).

---

## 3. Frame Composition & Visual Quality

Render frames at `1920x1080` RGB via Pillow + OpenCV and pipe raw `bgr24` directly
into `ffmpeg` (avoids massive intermediate video files):

1. **Full-screen plates replace, never extend**:
   - Cover, agenda, chapter cards, animated diagrams, and ending card map directly onto the spoken intro/segue timestamps in the EDL.
2. **Preserve native text clarity on screen recordings**:
   - **Terminal / browser demos**: crop tightly around active output region, scale with `cv.INTER_AREA` when downscaling, and render crisp syntax-highlighted command headers in native vector fonts above the crop.
   - **IDE / code walkthroughs**: prefer a **1:1 native-pixel crop** inside the right panel so code stays razor-sharp. When the code window scrolls, apply a `24 px` smooth white edge feather along scrolling borders so cut-off text lines fade cleanly.
   - **Caching**: cache static base plates (`@lru_cache`) so per-frame drawing runs fast.
3. **Subtle transitions**:
   - Use a `0.40 s` eased wipe with a thin accent sweep line between scenes; fade to black over the final `0.5 s`.

---

## 4. Subtitles & MP4 Chapters

1. **Concise soft subtitles (`mov_text` + `.srt`)**:
   - Map every caption's start/end through `at(...)`, enforcing non-overlapping bounds (`t2 = min(t1 + 5.2, at(next_t) - 0.06)`).
   - Clean spoken artifacts and trailing punctuation (`[，。？！：、]+(?=\n|$)`), replacing internal commas with double spaces for clean academic readability.
   - Mux as `mov_text` with `-metadata:s:s:0 language=zho -disposition:s:0 0` (off by default so it never covers live code unless the viewer enables captions).
2. **MP4 chapter metadata**:
   - Write an `FFMETADATA1` file listing every chapter (`START`/`END` in milliseconds, `title=...`) and pass `-map_chapters` so players display clickable chapter markers.

---

## 5. Size-Budgeted H.264 Encoding

Given a target file size cap `MAX_MB` and edited duration `DUR_SEC`:
1. Reserve safety margin (`0.85 * MAX_MB`) and audio bitrate (`128 kbps`):
   - `avg_video_kbps = max(800, int((0.85 * MAX_MB * 8192) / DUR_SEC) - 128)`
   - `maxrate_kbps = int(avg_video_kbps * 2.5)`
   - For mostly static slides + screen recordings, `1800–2500 kbps` at 1080p30 yields crystal-clear output around `6–9 MB/min`.
2. **Color & compatibility flags** (critical to avoid washed-out whites or playback failures):
   ```text
   -vf scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p
   -colorspace bt709 -color_trc bt709 -color_primaries bt709
   -movflags +faststart
   ```
3. **Encoder choice**:
   - Prefer `h264_nvenc` (`-preset p6 -tune hq -rc vbr -cq 17 -b:v <avg>k -maxrate <max>k -g 150 -bf 3`) when an NVIDIA GPU is present.
   - Automatically fall back to `libx264` (`-preset medium -crf 19 -maxrate <max>k -bufsize <2*max>k -g 150`) on CPU-only machines.

---

## 6. Two-Stage Verification (Mandatory)

### Stage A: Sample-Before-Render
Before encoding the full video:
- Render 12–24 checkpoint timestamps spanning every plate type, demo command, code transition, and diagram peak.
- Save a tiled contact sheet (`check_sheet.jpg`) and key full-res shots.
- Inspect the images visually to confirm:
  - Zero clipped or overflowing Chinese/English text.
  - Crop coordinates frame the actual terminal/code lines with no stray taskbars or cut-off prompts.
  - Accent colors, contrast, and alignment match the chosen style guide.

### Stage B: Post-Render Proof
After exporting the final `.mp4`:
1. **`ffprobe` structural assertions**:
   - Video stream is `h264`, `1920x1080`, `nb_frames == N`.
   - Audio stream duration matches video duration (`abs(audio_dur - video_dur) < 0.05`).
   - Subtitle stream is `mov_text` with expected cue count.
   - Chapters match expected count and timestamps.
   - Final file size is strictly below the user's limit (`size < MAX_BYTES`).
2. **Full-stream integrity decode**:
   ```powershell
   ffmpeg -xerror -v error -i "<output.mp4>" -map 0:v -map 0:a -f null -
   ```
3. **Visual spot-check**:
   - Decode key timestamps from the exported `.mp4`, verify first frame is non-black and final frame fades cleanly, generate a proof grid (`proof.jpg`) and optional interactive HTML tab switcher for quick user review.
