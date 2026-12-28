import asyncio



# #cou-routine func
# async def main():
#     print("Start of main coroutine")

# # main() --> Coroutine.object
# cr = asyncio.run(main())
# print(cr)

# #Define a coroutine that simulates a time-consuming task
# async def fetch_data(delay):
#     print("Fetching data...")
#     await asyncio.sleep(delay) #simulate and I/O operation with a sleep
#     print("Data fetched")
#     return {"data":"some data"} #Return some data

# #Define another coroutine that calls the first coroutine
# async def main():
#     print("Start of main coroutine")
#     task = fetch_data(2)

#     #Await the fetch_data coroutine, pausing execution of main until fetch_data completes
#     print("End of main coroutine")

#     result = await task
#     print(f"Received result: {result}")

#Run the main coroutine 
# asyncio.run(main())

#Define a coroutine that simulates a time-consuming task
async def fetch_data(delay, id):
    print("Fetching data... id :", id)
    await asyncio.sleep(delay) #simulate an I/O operation with a sleep 
    print("Data fetched, id:", id)
    return {"data": "some data", "id": id} #Return some data

#Define another coroutine that calls the first corouting
async def main():
    task1 = fetch_data(2, 1)
    task2 = fetch_data(2, 2)

    result1 = await task1
    print(f"Recieved result : {result1}")

    result2 = await task2 
    print(f"Recieved result : {result2}")


#Run the mian coroutine 
asyncio.run(main())