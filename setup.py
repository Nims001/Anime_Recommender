from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name = "anime_recommender",
    version = "1.0.0",
    author = "Nims",
    packages = find_packages(),
    install_requires = requirements,
)