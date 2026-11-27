# The model

The add-on downloads MossFormer2 the first time a video is separated; none of
it is in this archive. It is the 48 kHz speech enhancement checkpoint of
Alibaba's [ClearerVoice-Studio](https://github.com/modelscope/ClearerVoice-Studio),
[MossFormer2_SE_48K](https://huggingface.co/alibabasglab/MossFormer2_SE_48K),
released under the Apache License 2.0 ([Apache-2.0.txt](Apache-2.0.txt)), as
converted to GGUF by the audio.cpp project and published in
[audio-cpp/audio.cpp-gguf](https://huggingface.co/audio-cpp/audio.cpp-gguf),
which lists it under the same licence. It is fetched at the revision
`spec.MODEL_REVISION` names (in the add-on's source, `mossformer2_addon/spec.py`)
and checked against its pinned sha256.

| File | What it is | When it downloads |
|------|------------|-------------------|
| `MossFormer2-GGUF/mossformer2-se-48k-f32.gguf` (221 MB) | MossFormer2 SE 48K in 32-bit floats: keeps the speech of a mix | The first separation |
