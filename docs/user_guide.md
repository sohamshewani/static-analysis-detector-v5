# User Guide

## Running the Static Analysis

1. **Install the Tool**: Follow the instructions in the [Installation](installation.md) guide.
2. **Analyze a Python File**: Run the tool with a Python file as an argument.
   ```bash
   python -m static_analysis_detector --input-path path/to/your/code.py
   ```

3. **View the Report**: The tool will print a report containing any dead code and memory leaks found.

## Example

```bash
python -m static_analysis_detector --input-path path/to/your/code.py
```

This will output a report indicating any dead code or memory leaks in the specified Python file.

## Additional Tips

- **Customizing the Report**: Customize the report format by modifying the `Reporter` class.
- **Advanced Analysis**: For more advanced analysis, consider extending the `Analyzer` class to include additional checks.