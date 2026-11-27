"""What this add-on runs: MossFormer2 (speech enhancement), through audio.cpp.

Copyright 2026 Subtitld contributors
SPDX-License-Identifier: Apache-2.0

Everything that differs between Subtitld's audio.cpp separators is here; the
rest of the package is the same in each of them.
"""

ENV_PREFIX = 'MOSSFORMER2'           # options arrive as MOSSFORMER2_<KEY>
MODEL_NAME = 'MossFormer2'

# audio.cpp: the family, the task its session runs, and the load options.
FAMILY = 'mossformer2'
CMAKE_MODEL = 'mossformer2'          # its target in audio.cpp's CMakeLists (AUDIOCPP_MODELS)
TASK = 's2s'
LOAD_OPTIONS: dict[str, str] = {}

# What the model takes and gives back. MossFormer2's 48 kHz speech
# enhancement checkpoint (MossFormer2_SE_48K) keeps the speech of a mono mix;
# the add-on takes it as the voice, and the rest of the mix as the background.
RATE = 48000
CHANNELS = 1
OUTPUT = None                        # the named audio output; None for the session's single output

# The mix goes through in pieces of CHUNK_SEC, each overlapping the one before
# by OVERLAP_SEC, crossfaded: progress, a cancel between pieces, and memory
# that stays the same for a two-hour film.
CHUNK_SEC = 30.0
OVERLAP_SEC = 1.0

# How many frames the model's output lags its input; the add-on shifts it back
# so that the mix minus the voice leaves no echo of it in the background.
DELAY_FRAMES = 0

# The shortest piece the model takes; a shorter one (the end of a video, or a
# short clip) gets silence after it, which is cut off again.
MIN_PIECE_SEC = 0.0

# Where the weights come from: downloaded into the host's model cache on the
# first separation, from audio.cpp's model repository at a pinned revision,
# checked by sha256. (path in the repository, bytes, sha256)
MODEL_REPO = 'audio-cpp/audio.cpp-gguf'
MODEL_REVISION = 'dac3915042a8ddfbb79f87b108214fda57e4b753'
MODEL_DIRNAME = 'MossFormer2-GGUF'
MODEL_FILES = (
    ('MossFormer2-GGUF/mossformer2-se-48k-f32.gguf', 221204900,
     '5bf9c8bfc1b08a0c7a655a3cbd408967f0c807ad8cab3a3365cad5b8f743246c'),
)
MODEL_FILE = 'mossformer2-se-48k-f32.gguf'  # what audio.cpp loads, in that folder

# Weights in the archive instead (tools/build_native.py copies them from the
# audio.cpp tree): None here.
BUNDLED_WEIGHTS = None              # (folder, file) under assets/framework/audio_utilities
BUNDLED_SHA256 = None

# Memory and speed, for the messages.
RAM_GB = 0.6

# The weights' licence, in THIRD_PARTY_LICENSES/models/.
MODEL_LICENCE = 'Apache-2.0.txt'
