def shutdown(x):
    if x == "yes":
        print("Shut down")
    elif x == "no":
        print("Abort shutdown")
    else:
        print("Sorry")

    



response = input("Do you want to shut down: ")

shutdown(response)