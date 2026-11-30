from setuptools import setup

with open("requirements.txt") as f:
    lines = (line.strip() for line in f)
    requirements = [line for line in lines if line and not line.startswith("#")]

with open("VERSION.txt", "r") as f:
    VERSION = f.read().strip().strip('"')

setup(
    name="gym-forest",
    version=VERSION,
    author="Rigetti Computing",
    author_email="info@rigetti.com",
    description="Gym environments for quantum program synthesis",
    packages=["gym_forest", "gym_forest.envs"],
    include_package_data=True,
    # Dependent packages (distributions)
    install_requires=requirements,
)
