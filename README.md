# TSP Art

Generate traveling-salesperson routes that trace an input image's dark pixels. The script samples black pixels from a thresholded version of the image, solves a TSP over those points, and plots or saves the resulting path.

## Requirements
- Python 3.10+
- Dependencies in `requirements.txt`

## Setup
```bash
pip install -r requirements.txt
```

## Usage
Basic run (defaults: `Monalisa.png`, 900 points):
```bash
python tspart.py
```

Specify your own image and outputs:
```bash
python tspart.py path/to/image.png -n 1200 --seed 42 \
  --coords-out coordinates.txt --plot-out route.png --no-show
```

Flags:
- positional `image_path`: input image (default `Monalisa.png`)
- `-n`, `--points`: number of sampled black pixels
- `--seed`: random seed for reproducibility
- `--coords-out`: write sampled coordinates and order
- `--plot-out`: save the plotted route
- `--no-show`: skip interactive display (useful for headless runs)

## Notes
- The solver expects sufficient black pixels; reduce `--points` if your image is sparse.
