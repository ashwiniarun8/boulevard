"""Archive only reviewed files. Never glob the private data directory."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import sys

ROOT = Path(__file__).resolve().parents[1]
COMMON = ['README.md','REPORT.md','REPORT.html','REPORT.pdf','run.py','requirements.txt',
          'tests/test_environment.py','notebooks/Investigation.ipynb','exports/results.txt']
EXTRA = {
    'the-art-of-chance': ['src/art_of_chance/__init__.py','src/art_of_chance/experiments.py',
        'notebooks/00_mathematical_foundations.ipynb','tests/test_math.py',
        'exports/birthdays.csv','exports/precision.csv',
        'figures/coin.png','figures/birthdays.png','figures/pi.png','figures/doors.png'],
    'a-matter-of-time': ['src/matter_of_time/__init__.py','src/matter_of_time/analysis.py',
        'tests/test_analysis.py','feature_plot.py','exports/coefficients.csv','exports/schema.md',
        'figures/overall.png','figures/groups.png','figures/cohort.png','figures/forest.png',
        'figures/diagnostics.png','figures/feature-impact.png','figures/output.png']
}


def package(destination):
    destination.mkdir(parents=True, exist_ok=True)
    for slug, extra in EXTRA.items():
        directory = ROOT/'projects'/slug
        target = destination/f'VITMAS-{slug}.zip'
        files = COMMON + extra
        for name in files:
            path = directory/name
            if not path.is_file() or path.resolve() != path:
                raise ValueError(f'Missing file or unexpected symlink at {path}')
        if target.exists():
            with ZipFile(target) as archive:
                if (set(archive.namelist()) != {f'{slug}/{n}' for n in files}
                    or any(archive.read(f'{slug}/{n}') != (directory/n).read_bytes() for n in files)):
                    raise FileExistsError(f'{target} differs. Choose a fresh destination.')
        else:
            with ZipFile(target,'x',ZIP_DEFLATED) as archive:
                for name in files:
                    archive.write(directory/name,f'{slug}/{name}')
        print(target)


if __name__ == '__main__':
    package(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'submissions'/'v2')
