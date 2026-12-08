# Third-party notices

HumanTouch incorporates and adapts work from the following projects. Their licences
and copyright notices are reproduced here in full, as the licences require.

## Watermarks Remover

- **Original author:** Guillaume Meyer and contributors
- **Project:** Watermarks Remover
- **Repository:** https://github.com/guillaumemeyer/watermarks-remover
- **Licence:** MIT

**What HumanTouch took from it:** the Unicode detection tables (variation
selectors, combining grapheme joiners, noncharacters, reserved and private-use
code points, deprecated format controls, Khmer and Hangul fillers), the rules
for which of these are legitimate next to which scripts, and the look-alike
letter (homoglyph) table. They live in `skills/human/scripts/_audit_lib.py`,
which carries this notice in its header.

**What was changed:** the tables feed a read-only "Audit" mode, the Clean mode,
and two opt-in options (look-alike letter replacement, C2PA credential removal
for JPEG and PNG, written natively in HumanTouch). HumanTouch does not include
Watermarks Remover's detector scoring, its measure-and-rewrite loop, its HTTP
service or its hooks.

**What is not the original author's work:** the Audit command line
(`watermark_audit.py`), the merge with HumanTouch's own cleaner, the report
format and the tests are HumanTouch code.

```text
MIT License

Copyright (c) 2026 Guillaume Meyer and contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## claude-watermark-remover

- **Authors:** haidrrrry and contributors (a fork of Watermarks Remover)
- **Project:** claude-watermark-remover
- **Repository:** https://github.com/haidrrrry/claude-watermark-remover
- **Licence:** MIT

**What HumanTouch took from it:** the lists of AI-tool names (a strict tier and a loose tier) and the IPTC DigitalSourceType labels used to find AI labels in files. The same lists exist in Watermarks Remover by Guillaume Meyer. They live in `skills/human/scripts/_vendor_lib.py`, which carries this notice in its header. The idea of inspecting more formats (SVG, AVIF/HEIC, OpenDocument) follows the fork; the code for them is HumanTouch code.

**What was changed:** names match with word boundaries and only inside software and generator fields, never inside author or creator names. Names that are also common words match only in a generator declaration. Every result is reported as a claim made by the file. Nothing in this feature removes or rewrites anything.

**What was left out:** the statistical-text rewrite layer (Layer B) and `rewrite_text.py`, the MarkLLM, MarkDiffusion, ctrlregen and SynthID harnesses, pixel purification, the HTTP service and its Docker files, and the automatic removal of C2PA credentials. HumanTouch does not include any tool whose purpose is to evade AI detection.

```text
MIT License

Copyright (c) 2026 watermarks-remover contributors
Copyright (c) 2026 claude-watermark-remover contributors

claude-watermark-remover is a fork of the watermarks-remover project by
Guillaume Meyer (https://github.com/guillaumemeyer/watermarks-remover),
used under the MIT License. The original copyright notice above is retained
as that license requires.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
