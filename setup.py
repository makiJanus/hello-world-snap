from setuptools import setup, find_packages

setup(
    name="hello-world-snap",
    version="1.0.0",
    description="Simple Hello World service snap",
    author="Your Name",
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'hello-world=hello_world.main:main',
        ],
    },
    python_requires='>=3.10',
)
