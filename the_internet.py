"""
File:    the_internet.py
Author:  Ezra Medina
Date:    11/25/2024
Section: Section 10
E-mail:  ezram1@umbc.edu
Description: Runs the simple version of the internet
"""


# main function that runs the internet
def run_the_internet():
    """

    :return:
    """
    
    # dictionary
    servers = {}
    main_server = ''

    # print statement
    print("Welcome to the Internet")

    # input
    server = input('>>> ').split()

    # while loop that validates
    while len(server) == 0:

        # input
        server = input('>>> ').split()

    # while loop
    while server[0] != 'quit':

        # creates a new server
        if server[0] == "create-server":

            #variables
            server_name = server[1]
            ip_v4_address= server[2]

            # calls create server function
            create_server(server_name, ip_v4_address,servers)

        # creates a connection between two servers
        elif server[0] == "create-connection":

            # variables
            server_1 = server[1]
            server_2 = server[2]
            connect_time = server[3]

            # validates statement
            if (server_1 not in servers) or (server_2 not in servers):
                print("cannot connect at this time")

            # continues if valid
            else:
                create_connection(server_1, server_2, connect_time, servers)

        # traces the route
        elif server[0] == "traceroute" or server[0] == "tracert":

            # variables
            server_name = server[1]
            times = 0
            calls = 0
            ip = False

            # converts to server name if ip-address
            if len(server[1].split('.')) == 4:
                for trace in servers:
                    if servers[trace]["ip_address"] == server[1]:
                        server_name = trace
                        ip = True

            # verifies the traceroute
            if main_server == '' or server_name == main_server or len(servers[server_name]["connections"]) == 0:
                print('cannot trace route at this time')


            # convers if server name is an intiger
            elif ip:
                ip_address = servers[server_name]["ip_address"]
                print(f'Tracing a route to {server_name} [{ip_address}]')
                traceroute(server_name, servers, main_server, times, calls, [])

            # continues if true
            else:
                print(f'Tracing route to {server_name} [{server_name}]')
                traceroute(server_name, servers, main_server, times, calls, [])




        # displays all the current servers
        elif server[0] == "display-servers" or server[0] == "display-server":

            # checks if there are any servers in the dictionary
            if len(servers) == 0:
                print('There are currently no servers')

            # continues if there are servers in the dictionary
            else:
                display_servers(servers)

        # configures the ip-address
        elif server[0] == "ip-config":

            # checks if there is something in the start server function
            if len(main_server) > 1:
                ip_config(main_server,servers)
            else:
                print('cannot ping at this time')

        # times the ping
        elif server[0] == "ping":
            server_name = server[1]

            # converts to server name if ip-address
            if len(server[1].split('.')) == 4:
                for trace in servers:
                    if servers[trace]["ip_address"] == server[1]:
                        server_name = trace

            # checks to see if set server is not empty and if the server is in the servers list
            if server_name in servers and main_server != '':
                time = 0
                ping(server_name, servers, main_server, time, [])

            # prints if invalid
            else:
                print('cannot ping at this time')

        # sets the server
        elif server[0] == "set-server":
            server_name = server[1]

            if len(server[1].split('.')) == 4:
                for trace in servers:
                    if servers[trace]["ip_address"] == server[1]:
                        server_name = trace

            main_server = set_server(server_name, servers, main_server)

        # prints if input is invalid
        else:
            print("Invalid input. Try again")

        # restates input to prevent infinite loop
        server = input('>>> ').split()

    print('Thank you for using The Internet')

# creates a server
def create_server(server_name, ip_v4_address, servers):
    """

    :param server_name: the name of the server
    :param ip_v4_address: the ip address of the server
    :param servers: a dictionary of the servers
    :return:
    """
    # boolean
    is_unique = True
    valid = ip_v4_address.split('.')

    #validates ip_address
    for i in range(len(valid)):
        if int(valid[i]) >= 255:
            is_unique = False

    # checks if ip_address is in use
    for key in servers:
        if ip_v4_address == servers[key]["ip_address"]:
            is_unique = False

    # connects the two servers
    if is_unique:
        print(f'Success: A server name with name {server_name} was created at ip {ip_v4_address}')
        servers[server_name] = {"ip_address":ip_v4_address, "connections":[], "times":[]}

    # prints if ip_address is in use or is invalid
    else:
        print(f'ip address {ip_v4_address} is already in use or is invalid')

# creates a connection between two servers
def create_connection(server_1, server_2, connection_time, servers):
    """

    :param server_1: the first server's name
    :param server_2: the second server's name
    :param connection_time: time for the two servers to connect
    :param servers: dictionary of all the serverss
    :return:
    """

    # validates to see if there is a connection
    if server_1 not in servers[server_2]["connections"]:
        servers[server_1]["connections"].append(server_2)
        servers[server_2]["connections"].append(server_1)
        servers[server_1]["times"].append(connection_time)
        servers[server_2]["times"].append(connection_time)
        print(f'A server with name {server_1} is now connected to {server_2}')

    #prints if the servers are already connected
    else:
        print(f"{server_1} and {server_2} already have a connection")


# sets the server
def set_server(server_name, servers, start_server):
    """

    :param server_name: name of the servers
    :param servers: dictionary of the list of servers
    :param start_server: the server that is going to be set
    :return: returns the unchanged or changed server names
    """
    # runs if server name not in servers
    if server_name not in servers:
        print('cannot set server at this time')
        return start_server

    # runs if server name is in servers
    else:
        print(f"Server {server_name} was selected")
        return server_name


# ping function
def ping(server_name,servers, start_server, time, visited):
    """
    :param server_name: address or name of the server
    :param servers: dictionary of servers
    :param start_server: start server
    :param time: checks time of ping
    :param visited: shows visited servers
    :return: returns server name or function for recursion
    """
    # variables
    path = []
    ip = servers[server_name]["ip_address"]

    # base case
    if server_name == start_server:
        print(f'Reply from {ip} time = {time} ms')
        return[server_name]


    visited.append(start_server)

    # checks through dictionary
    for connection in servers[start_server]["connections"]:

        # checks the index of the list
        if connection not in visited:

            # checks the index of the dictionary
            for i in range(len(servers[start_server]["connections"])):

                # checks if the index annd connection are equal
                if connection == servers[start_server]["connections"][i]:
                    time += int(servers[start_server]["times"][i])

            # recursion
            path = ping(server_name, servers, connection, time, visited)
            if path:
                return [start_server] + path

# traceroute function
def traceroute(server_name, servers, start_server, times, calls, visited):
    """

    :param server_name: name of the server we want to trace to
    :param servers: dictionary of servers
    :param start_server: start of tracefile
    :param times: time it takes to get from one server to another
    :param calls: the amount of calls made to the function
    :param visited: displays websites already visited
    :return: returns server name or function for recursion
    """

    # prints the traceroute
    print("\t", calls, "\t", times, "\t", servers[start_server]["ip_address"], "\t", start_server)

    path = []

    # base case
    if server_name == start_server:
        print("Trace Complete")
        return[server_name]

    # appends visited list
    visited.append(start_server)

    # checks through dictionary
    for connection in servers[start_server]["connections"]:

        # verifies if not in server
        if connection not in visited:

            # checks the index of the dictionary
            for i in range(len(servers[start_server]["connections"])):

                # checks if the index and the connection are equal
                if connection == servers[start_server]["connections"][i]:
                    times = servers[start_server]["times"][i]

            # recursion
            path = traceroute(server_name, servers, connection, times, calls + 1, visited)

            # returns path
            if path:
                return [start_server] + path


# ip config function
def ip_config(ip_v4_address,servers):
    """

    :param ip_v4_address: ip address of the server
    :param servers: dictionary of servers
    :return:
    """
    # print function for ip-config
    print(ip_v4_address, "\t", servers[ip_v4_address]["ip_address"])

# displays all of the current servers, their ip addresses, and times
def display_servers(servers):
    """

    :param servers: dictionary of servers
    :return:
    """

    # prints main server
    for key in servers:
        print(key, "\t" ,end='',)

        # prints ip address of first server
        for ip in servers[key]["ip_address"]:
            print(ip, end='')

        print("\t")


        # prints connected servers, their ip address, and time limits
        for i in range(len(servers[key]["connections"])):
            connection = servers[key]["connections"][i]
            address = servers[key]["ip_address"]
            times = servers[key]["times"][i]
            print("\t", connection,"\t", address, "\t",times)
        print()


#main function
if __name__ == '__main__':
   run_the_internet()
