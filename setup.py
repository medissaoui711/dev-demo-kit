from setuptools import setup, find_packages
import pathlib

here = pathlib.Path(__file__).parent.resolve()
long_description = (here / "README.md").read_text(encoding="utf-8")

setup(
    name="dev-demo-kit",
    version="0.2.0",
    description="🎬 Professional demo generator - Turn before/after images into stunning videos and GIFs",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Your Name",
    author_email="your.email@example.com",
    url="https://github.com/yourusername/dev-demo-kit",
    packages=find_packages(exclude=["tests", "examples"]),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Multimedia :: Graphics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.7",
    install_requires=[
        "opencv-python>=4.5.0",
        "pillow>=8.0.0",
        "imageio>=2.9.0",
        "numpy>=1.19.0",
    ],
    extras_require={
        "dev": ["pytest", "pytest-cov", "flake8", "black", "mypy"],
        "ffmpeg": ["imageio[ffmpeg]"],
    },
    entry_points={
        "console_scripts": [
            "demo-maker=demo_kit.cli:main",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/yourusername/dev-demo-kit/issues",
        "Source": "https://github.com/yourusername/dev-demo-kit",
    },
)
