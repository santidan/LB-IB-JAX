from pathlib import Path

from setuptools import find_packages, setup


BASE_DIR = Path(__file__).parent


def read_requirements() -> list[str]:
	requirements_file = BASE_DIR / "requirements.txt"
	if not requirements_file.exists():
		return []

	requirements = []
	for line in requirements_file.read_text().splitlines():
		line = line.strip()
		if line and not line.startswith("#"):
			requirements.append(line)
	return requirements


setup(
	name="jax-lab",
	version="0.1.0",
	description=(
		"Differentiable, accelerated Lattice Boltzmann library for multiphase and "
		"multiphysics flows in JAX"
	),
	packages=find_packages(include=["src", "src.*"]),
	include_package_data=True,
	install_requires=read_requirements(),
)
