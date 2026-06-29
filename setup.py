from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

with open("requirements.txt", "r", encoding="utf-8") as f:
    requirements = [
        line.strip() for line in f
        if line.strip() and not line.startswith("#")
    ]

setup(
    name="seo-kutuphane",
    version="1.0.0",
    author="yasar-afk",
    description="SEO analiz ve optimizasyon kutuphanesi",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yasar-afk/seo-kutuphane",
    py_modules=["app", "config"],
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=requirements,
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Internet :: WWW/HTTP :: Indexing",
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    entry_points={
        "console_scripts": [
            "seo-kutuphane=app:main",
        ],
    },
)
