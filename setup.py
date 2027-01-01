from setuptools import find_packages, setup

setup(
    name="cierzo_ch20",
    version="0.1.0",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    entry_points={
        "console_scripts": [
            "transformar=cierzo_ch20.trabajos:transformar",
            "verificar=cierzo_ch20.trabajos:verificar",
        ]
    },
)