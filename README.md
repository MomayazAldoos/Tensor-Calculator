# Tensor Calculator

A Python-based tensor calculator built using PyTorch that performs basic tensor operations and statistical analysis.

## Project Overview

This project was developed as part of my learning journey in machine learning and tensor operations. The calculator provides an interactive command-line interface for performing fundamental tensor computations that are essential in deep learning and scientific computing.

## Features

- **Tensor Addition**: Add two tensors of the same shape
- **Tensor Multiplication**: Element-wise multiplication of tensors
- **Matrix Multiplication**: Demonstration of matrix multiplication with randomly generated matrices
- **Tensor Statistics**: Calculate mean, sum, maximum, minimum, device location, and data type of tensors
- **Interactive Interface**: User-friendly menu-driven interface for easy operation selection

## Prerequisites

- Python 3.11 
- PyTorch library

### Available Operations

1. **Add Two Tensors**
   - Enter two tensors with the same dimensions
   - Example input: `1,2,3,4` and `5,6,7,8`
   - Result: Element-wise addition

2. **Multiply Two Tensors**
   - Enter two tensors with the same dimensions
   - Example input: `2,3,4` and `1,2,3`
   - Result: Element-wise multiplication

3. **Matrix Multiplication**
   - Demonstrates matrix multiplication using randomly generated matrices
   - Shows the process and results of multiplying a 2x3 matrix with a 3x4 matrix

4. **Tensor Statistics**
   - Enter a tensor to get comprehensive statistical information
   - Example input: `1,2,3,4,5`
   - Provides: mean, sum, maximum, minimum, device, and data type

5. **Exit**
   - Safely exit the calculator

### Input Format

When prompted to enter tensors, use comma-separated values without spaces:
- Correct: `1,2,3,4,5`
- Correct: `10.5,20.3,30.7`
- Incorrect: `1, 2, 3, 4, 5` (spaces after commas may cause issues)

## Technical Details

- Built with PyTorch for tensor operations
- Implements error handling for mismatched tensor shapes
- Supports floating-point tensor operations
- Uses CPU device for computations
- Interactive loop design for multiple operations

## Learning Outcomes

Through this project, I gained hands-on experience with:
- PyTorch tensor operations and methods
- Python programming best practices
- Error handling and user input validation
- Command-line interface design
- Git version control and GitHub repository management


