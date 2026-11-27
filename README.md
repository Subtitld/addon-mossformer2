# MossFormer2 add-on for Subtitld

Separates the voice of a video from what is not speech, at 48 kHz, for
[Subtitld](https://subtitld.org), with the speech enhancement model of
Alibaba's [ClearerVoice-Studio](https://github.com/modelscope/ClearerVoice-Studio),
[MossFormer2_SE_48K](https://huggingface.co/alibabasglab/MossFormer2_SE_48K).
Offline, on the CPU, with no PyTorch, in about a fifth of the time the video
plays. Subtitld then plays the voice and the background on their own; the
cleaned voice also gives transcription a better start.

It serves the `audio.separate` task, like Subtitld's built-in ffmpeg
separator. MossFormer2 is made to keep speech: noise, room and much of the
music go to the background. Singing is not speech to it; for a song, use the
HTDemucs add-on.

## What it needs

- **Disk:** the model, 221 MB, downloads from Hugging Face on the first
  separation, at a pinned revision, checked by sha256, into Subtitld's model
  cache. An interrupted download resumes. `HF_ENDPOINT` points it at a mirror;
  `MOSSFORMER2_MODEL_DIR` at a folder that already holds the file. While it
  separates, the add-on keeps the decoded sound in Subtitld's temporary
  folder: about 11 MB a minute of video.
- **Memory:** about 400 MB, whatever the length of the video: the sound goes
  through the model in 30-second pieces.
- **Time:** a minute of video takes about 11 seconds on an Intel Core
  i7-13700T (8 performance cores).

After the download nothing leaves the machine.

## What it gives back

Two 48 kHz mono FLAC files, as the built-in separator does: the voice (what
MossFormer2 keeps), and the background, which is the rest of the mix (the
video's sound minus the voice).

## Settings

| Setting | Default | |
|---|---|---|
| CPU threads | 0 | the performance cores on a CPU that has efficiency cores too, else one per core |

## How it runs the model

The model is run by [audio.cpp](https://github.com/0xShug0/audio.cpp)
(Apache-2.0), a C++ runtime on ggml, which the add-on calls through its C API
with ctypes. `tools/build_native.py` builds it from source at a pinned commit
with only the MossFormer2 family compiled in. ggml picks the build for the
processor it runs on, from SSE4.2 to AVX-512.

ffmpeg (Subtitld's own) reads the video's first audio track, at 48 kHz mono.
The model takes it in 30-second pieces, each overlapping the one before by a
second, and the overlaps are crossfaded; a cancel stops it between two
pieces. ffmpeg then writes the two files. The model is MossFormer2 SE 48K in
32-bit floats, as audio.cpp's project converted it. The add-on itself needs
nothing but Python's standard library.

## Building

Linux, in the AlmaLinux 8 container, so the archive runs on glibc 2.28 and
newer (needs Docker):

```bash
tools/build_linux.sh                      # audio.cpp, tests, the bundle, the archive
tools/test_archive.sh almalinux:8         # the archive, installed as Subtitld does, on AlmaLinux 8
```

`MOSSFORMER2_TEST_MODELS_DIR` (a folder holding `mossformer2/MossFormer2-GGUF/`) also
has the archive's self-test run the model there. From source:

```bash
python tools/build_native.py              # Linux: tools/build_native_linux.sh
pip install -e '.[build,dev]'
pytest                                    # the tests marked `weights` run once the model is in the cache
pyinstaller pyinstaller.spec --noconfirm
dist/mossformer2-addon/mossformer2-addon --self-test
```

The tests need ffmpeg on `PATH`. The release workflow builds, proves and
publishes every platform on a tag `v<version>` matching `manifest.json`; a
manual run can build only some platforms (`targets`).
`tools/assemble_licences.py` fails the build when a native file in the bundle
has no notice.

## Licence

The add-on, the MossFormer2 weights and audio.cpp are Apache-2.0, with ggml,
cJSON and libyaml (MIT) compiled into audio.cpp. `THIRD_PARTY_LICENSES/` in
each archive lists every file and its notice.
