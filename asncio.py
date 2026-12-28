import asyncio



# #cou-routine func
# async def main():
#     print("Start of main coroutine")

# # main() --> Coroutine.object
# cr = asyncio.run(main())
# print(cr)

#Define a coroutine that simulates a time-consuming task
async def fetch_data(delay):
    print("Fetching data...")
    await asyncio.sleep(delay) #simulate and I/O operation with a sleep
    print("Data fetched")
    return {"data":"some data"} #Return some data

#Define another coroutine that calls the first coroutine
async def main():
    print("Start of main coroutine")
    task = fetch_data(2)

    #Await the fetch_data coroutine, pausing execution of main until fetch_data completes
    print("End of main coroutine")

    result = await task
    print(f"Received result: {result}")

#Run the main coroutine 
asyncio.run(main())