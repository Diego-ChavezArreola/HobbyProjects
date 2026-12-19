from setuptools import setup
setup(
    name = 'anicover',
    version = '0.1.0',
    packages = ['anicover'],
    install_requires = [
        'requests',
        'Pillow',
        'tqdm',
        'fuzzywuzzy[speedup]',
        'pywin32; sys_platform == "win32"',
    ],
    entry_points = {
        'console_scripts':[
            'anicover = anicover.__main__:main'
        ]
    }
)