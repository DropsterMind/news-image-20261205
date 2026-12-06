// news-image-20261205 entry: copy the bundled front-page image to the output.
// The picture is a deterministic 1024x1024 PNG drawn by draw.py from the
// verified stories of Saturday 5 December 2026.
import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
