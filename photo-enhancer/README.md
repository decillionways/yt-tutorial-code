# Build a photo enhancer in Python

Fixes a dark, grainy, small photo in four steps with OpenCV, a free image library. `enhance.py` is the whole program. `dark.jpg` is a sample photo to try it on.

| Step | What the code does | What you get |
|---|---|---|
| Quality | averages patches that look alike, so random camera grain cancels out | a cleaner photo and a smaller file |
| Brightness | gives each shade its own boost, so black stays black | hidden detail shows |
| Contrast | cuts the photo into 64 tiles and widens the gap between light and dark in each | shapes stand out |
| Resolution | doubles the width and height, then sharpens the edges | a smooth zoom, and small text that software can read |

Quality goes first on purpose. If you brighten first, you brighten the grain too.

## Benefits
- **Dark photos become usable.** The sample went from 12% light to 46%. Before we darkened it, the photo was at 45%.
- **Software can read small text.** On a tiny made-up receipt, a text reader (Tesseract) got 2 of 23 words right before and 21 after. Over 72 small scans it went from 64% to 93%.
- **Smaller files.** The enhanced sample is 123 KB. The same photo with the grain left in is 235 KB.

## Where enterprise applications use this
- **Food delivery apps:** Uber Eats [finds low-quality food photos and improves their lighting and resolution](https://www.uber.com/us/en/newsroom/merchant-product/). It uses AI, but the job is the same as the brightness and resolution steps here.
- **Banks:** Oracle's banking software [removes specks from scans and sets their size](https://docs.oracle.com/en/industries/financial-services/microservices-common/14.7.5.0.0/cmcug/image-processing.html) before it reads the text.

## Install and run
Mac or Linux:
```
python3 -m venv env
source env/bin/activate
pip install opencv-python numpy
python enhance.py dark.jpg
```
Windows (PowerShell):
```
python -m pip install opencv-python numpy
python enhance.py dark.jpg
```
It saves `enhanced.jpg` and prints:
```
Light: 12% to 46%
Width: 902 px
```
To fix your own photo, put it in this folder and use its name instead of `dark.jpg`. Tested on Python 3.13 with OpenCV 5.1 and 4.14.

## Change the look
| Too much or too little | Change this |
|---|---|
| Looks too smooth, or still grainy | the `8` in the Quality step: `4` keeps more fine detail, `10` removes more grain |
| Too dark or too bright | the `0.4` in the Brightness step: `0.5` is brighter, `0.3` is darker |
| Contrast is too strong or too weak | the `2.0` in the Contrast step: `1.0` is softer, `3.0` is stronger |

## Before using this in production
- Keep the original photo, so a bad fix can be undone.
- Check results before they go live. Strong settings can smear fine detail such as fur or fabric.
- `enhanced.jpg` is replaced on every run. Save each result under its own name.
- Limit photo size and run big batches in a queue. A 12-megapixel photo took about 13 seconds and 700 MB of memory on a 2-core computer.
- For uploads from other people, accept only real image files and keep OpenCV up to date.
- Making a photo bigger cannot bring back lost detail. AI upscalers can add detail, but some of it may be invented.
- If you want software to read the text, test on your own scans. In our tests this helped small scans, but not photos that were only dark.

## Sample photo
`dark.jpg` is the cat photo that comes with [scikit-image](https://scikit-image.org) (CC0, free to use). We darkened it on purpose for the test.
