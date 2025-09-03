from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="Medicare",
    version="0.1",
    author="Riya_Patel",
    packages=find_packages(),
    install_requires = requirements,
)