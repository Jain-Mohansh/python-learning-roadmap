"""List distributions visible to this interpreter."""
from importlib.metadata import distributions

for package in sorted(distributions(), key=lambda p: p.name.lower()):
    print(f"{package.name}=={package.version}")
