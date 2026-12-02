# Gear5

Gear5 is a lightweight Python package for compressing images easily using Pillow.

## Features

- Simple image compression
- Adjustable image quality
- JPEG output
- Easy Python integration

## Installation

```bash
pip install gear5
```

## Usage

```python
import gear5

gear5.compress("photo.jpg", "compressed.jpg", quality=50)
```

## Parameters

| Parameter | Description |
|---|---|
| input_path | Path to the original image |
| output_path | Path to save the compressed image |
| quality | JPEG quality setting |

## Requirements

- Python 3.9 or higher
- Pillow

## Future Improvements

- PNG and WebP compression
- Bulk image compression
- Target file size compression
- Command-line interface

## Contributions

Suggestions, bug reports and contributions are welcome.