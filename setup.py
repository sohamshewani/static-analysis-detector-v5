from setuptools import setup, find_packages

setup(
    name='static_analysis_detector',
    version='0.1.0',
    packages=find_packages('src'),
    package_dir={'': 'src'},
    include_package_data=True,
    install_requires=open('requirements.txt').read().splitlines(),
    entry_points={'console_scripts': ['static_analysis_detector = static_analysis_detector.__main__:main']},
    python_requires='>=3.7',
    zip_safe=False,
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    keywords='static analysis, dead code, memory leaks, Python',
)