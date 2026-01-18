def main():
    phone = "+1 617-495-1000"
    print(phone[-4:])

    #Tuples
    coordinates = (42.376, -71.115)
    latitude, longitude = coordinates
    print(f"Latitude: {coordinates[0]}")
    print(f"Lontitude: {coordinates[1]}")
    coordinates[0]= -42.376
    #Tuples is more efficient for a collection of FIXED data
main()
