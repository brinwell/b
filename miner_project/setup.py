from setuptools import setup, Extension

module = Extension(
    "fastsha256",
    sources=["fastsha256.c"],
    extra_compile_args=["-O3", "-march=armv8-a", "-mfpu=neon", "-ftree-vectorize"],
)

setup(
    name="fastsha256",
    version="1.0",
    ext_modules=[module]
)
