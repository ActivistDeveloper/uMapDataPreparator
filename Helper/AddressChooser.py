class AddressChooser:

    def ask_for_address(self, address_options):
        address_option_count = len(address_options)
        for i in range(address_option_count):
            print(str(i) + ": " + str(address_options[i]))
        selected_address = None
        while selected_address == None:
            input_string = input("Which address is matching?")
            matching_address_index = -1
            try:
                matching_address_index = int(input_string)
                if(matching_address_index >= 0 and matching_address_index < address_option_count):
                    selected_address = address_options[matching_address_index]
            except:
                print("Please enter an integer!")
            
            return selected_address 