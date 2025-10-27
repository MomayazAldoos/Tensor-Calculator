import torch 

def tensor_calculator():
    while True:
        print("\nOperations:")
        print("1. Add Two tensors")
        print("2. Multiply two tensors")
        print("3. Matrix multiplication)")
        print("4. Tensor statistics")
        print("5. Exit")

        User_input = input("\nChoose operation(1-5): ")

        #Add Tow Tensors
        if User_input == "1":
            print("\nEnter your first tensor")

            a = torch.tensor([float(x) for x in input().split(",")])
            b = torch.tensor([float(x)for x in input().split(",")])
            if a.shape == b.shape:
                  result = a+b
                  print(f"Results: {result}")
            else:
                 print("Error: tensors must have the same shape!")

        elif User_input == "2":
            print("\nEnter your first tensor")
            a = torch.tensor([float(x) for x in input().split(",")])
            b = torch.tensor([float(x)for x in input().split(",")])

            if a.shape == b.shape:
                 result = a * b
                 print(f"Results: {result}")
            else:
                 print("Error: tensors must have the same shape!")
        elif User_input == "3":
             # Matrix multiplication demo
             A = torch.randn(2, 3)
             B = torch.randn(3, 4)
             C= torch.matmul(A, B)
             print(f"Matrix A of (2, 3):\n{A}")
             print(f"Matrix B of (3, 4):\n{B}")
             print(f"Results of A @ B (2, 4):\n{C}")

        elif User_input == "4":
             print("\nEnter your tensor (comma-separated values):")

             data = torch.tensor([float(x) for x in input().split(",")])
             print(f"Your tensor: {data}")
             print(f"Your tensor mean: {torch.mean(data)}")
             print(f"Your tensor sum: {torch.sum(data)}")
             print(f"Your tensor max: {torch.max(data)}")
             print(f"Your tensor min: {torch.min(data)}")
             print(f"Your tensor device: {data.device}")
             print(f"Your tensor data type is: {data.dtype}")
            
        elif User_input == "5":
             print("Exiting the calculator...")
             break
        else:
             print("Error: Invalid input, please try again.")
        

if __name__ == "__main__":
     tensor_calculator()