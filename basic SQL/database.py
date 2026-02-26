
def fresh_printer(database, arg1):#this is the base "print table " fucntion
    #prints a table from the database for a given table name (arg1).
    dict1 = database[arg1]
    dict1_keys = list(dict1.keys())
    dict2 = dict1
    result1 = ""
    biggest = []
    for y in range(len(dict1_keys)):#finds maximum width using loops
        placeholder = []
        placeholder.append(str(dict1_keys[y]))
        for k in range(len(dict1[dict1_keys[y]])):
            placeholder.append(str(dict1[dict1_keys[y]][k]))
        placeholder.sort(key=len)
        biggest.append(placeholder[-1])

    for j in dict2:#updates dict based on new input
        for k in result1:
            dict1[j][k] = dict2[j]

    ##creates new table and returns it
    for k in range(len(dict1_keys)):
        a = int(len(biggest[k])) + 2
        result1 += ("+" + "-" * a)
    result1 += f"+\n"
    for k in range(len(dict1_keys)):
        a = int(len(biggest[k])) + 2
        result1 += "|{:<{}}".format(" " + dict1_keys[k],a)
    result1 += (f"|\n")
    for k in dict1.keys():
        a = int(len(biggest[dict1_keys.index(k)])) + 2
        result1 += ("+" + "-" * a)
    result1 += f"+\n"
    for i in range(0, len(dict1[dict1_keys[0]])):  # come back to this
        for k in dict1.keys():
            a = int(len(biggest[dict1_keys.index(k)])) + 2
            result1 += "| {:{}}".format(dict1[k][i], a - 1)
        result1 += (f"|\n")
    for k in range(len(dict1_keys)):
        a = int(len(biggest[k])) + 2
        result1 += ("+" + "-" * a)
    result1 += (f"+\n")
    return result1


def keysorter(database, arg1, input):  # finds interception of inputs for the given table(arg1)
    dict1 = database[arg1]
    keys = list(input.keys())
    values = list(input.values())
    for i in keys:
        keys[keys.index(i)] = str(i)
    for i in values:
        values[values.index(i)] = str(i)

    result1 = []
    temp_result = []
    # Compares indexes to find rows that match.
    for k in range(0, len(keys)):
        for i in enumerate(dict1[keys[k]]):
            if i[1] == values[k]:
                temp_result.append(i[0])
        temp_result = set(temp_result)
        result1.append(temp_result)
        temp_result = []
    #finds intersections between rows
    temp_result = result1[0]
    for k in range(0, len(result1)):
        result1.pop(0)
        if len(result1) == 0:
            break
        temp_result = temp_result & set(result1[0])
    result1 = temp_result
    return result1


def CREATE_TABLE(arg1, arg2):
    # Creates a new table with specified column names.
    dict1 ={}
    list1 = arg2.split(",")
    result1 = (f"#######################################################\n")
    result1 = (f"###################### CREATE #########################\n"
               f"Table '{arg1}' created with columns: {list1}\n") + result1
    for i in list1:
        dict1[i]=[]
    print(result1)
    return dict1


def INSERT(database, arg1, arg2):
    # Inserts a new rows to the specified table.
    list2 = arg2.split(",")
    try:
        dict1 = database[arg1]
        dict2 = dict1
        list1 = list(database[arg1].keys())
        # adds new input to table.
        for y in range(len(list1)):
            if list1[y] not in dict2:
                dict2[list1[y]] = []
            dict2[list1[y]].append(list2[y])
        for y in dict2:
            dict1[y] = dict2[y]
        result1 =(f"###################### INSERT #########################\nInserted into '{arg1}': {tuple(list2)}\nTable: {arg1}\n"
                  + fresh_printer(database, arg1) +"\n#######################################################\n")
        print(result1)
        return dict1
    except KeyError:# Handles errors where the specified table(arg1) does not exist
        print(f"###################### INSERT #########################\nTable '{arg1}' not found\nInserted into {arg1}: {tuple(list2)}\n"
              f"#######################################################\n")
        pass


def SELECT(database, arg1, section_value, whattofind):
    #finds rows based on conditions or all rows if no condition.
    try:
        dict1 = database[arg1]
        result = []
        temp = []#temporary list to use
        if whattofind == "*":
            list2 =list(database[arg1].keys())
        else:
            list2 = whattofind.split(",")
        result1 = keysorter(database, arg1, section_value)
        for j in result1:
            for k in list2:
                temp.append(dict1[k][int(j)])
            temp = tuple(temp)
            result.append(temp)
            temp = []
        print(f"###################### SELECT #########################\nCondition: {section_value}\n"
              f"Select result from '{arg1}': {result}\n#######################################################\n")
    except KeyError as e:
        e =str(e).strip("'")
        if e == arg1:# Handles missing table errors.
           print(f"###################### SELECT #########################\nTable '{arg1}' not found\nCondition: {section_value}\nSelect result from {arg1}: None"
                 f"\n#######################################################\n")
        elif e in whattofind.split(","):# Handles missing column errors in.
            print(f"###################### SELECT #########################\nColumn {e} does not exist\nCondition: {section_value}\nSelect result from {arg1}: None"
                  f"\n#######################################################\n")
            pass
        elif e in section_value.keys():# Handles missing condition errors.
            print(f"###################### SELECT #########################\nColumn {e} does not exist\nCondition: {section_value}\nSelect result from {arg1}: None"
                  f"\n#######################################################\n")
            pass


def UPDATE(database, arg1, withwhat, whichones):
    try:
        dict1 = database[arg1]
        result2 = keysorter(database, arg1, whichones)# finds interception
        dict2 = withwhat
        result2 = list(result2)
        #Modifys columns with the given values.
        for j in dict2:
            for k in result2:
                dict1[j][k] = dict2[j]
        result1 = fresh_printer(database, arg1)
        print(f"###################### UPDATE #########################\n"
              f"Updated '{arg1}' with {withwhat} where {whichones}\n{len(result2)} rows updated\n")
        print(result1 +"#######################################################\n")
        return dict1
    except KeyError as e:
        e =str(e).strip("'")
        if e == arg1:# Handles missing table errors.
           print(f"###################### UPDATE #########################\nUpdated '{arg1}' with {withwhat} where {whichones}\nTable {arg1} not found\n0 rows updated"
                 f"\n#######################################################\n")
           pass
        elif e in withwhat.keys():# Handles missing column errors in.
            dict1 = database[arg1]
            result1 = f"###################### UPDATE #########################\nUpdated '{arg1}' with {withwhat} where {whichones}\nColumn {e} does not exist\n0 rows updated"
            result1 += f"\n\ntable {arg1}:\n" + fresh_printer(database, arg1) +"\n#######################################################\n"
            return dict1
            pass
        elif e in whichones.keys():# Handles missing condition errors.
            dict1 = database[arg1]
            result1 = f"###################### UPDATE #########################\nUpdated '{arg1}' with {withwhat} where {whichones}\nColumn {e} does not exist\n0 rows updated"
            result1 += f"\n\ntable {arg1}:\n" + fresh_printer(database, arg1) +"\n#######################################################\n"
            print(result1)
            return dict1
            pass


def JOIN(database, input1, input2, onwhat):
    # joins two tables on a specified column merging their rows.
    try:
        dict1 = database[input1]
        dict2 = database[input2]
        dict1list = list(dict1[onwhat])
        dict2list = list(dict2[onwhat])
        dict1_keys = list(dict1.keys())
        dict2_keys = list(dict2.keys())
        joinedList = []
        joinedListReverse = []
        # Identify rows where the values in the join column match.
        for i in range(len(dict1list)):
            for k in range(len(dict2list)):
                if dict1list[i] == dict2list[k]:
                    joinedListReverse.append(k)
                    joinedList.append(i)
        result1 = (f"####################### JOIN ##########################\nJoin tables '{input1}' and '{input2}'\n"
                   f"Join result ({len(joinedList)} rows):\n\nTable: Joined Table\n")
        biggest = []
        biggest2 = []
        #finds maximum width using loops for the first table
        for y in range(len(dict1_keys)):
            placeholder = []
            placeholder.append(str(dict1_keys[y]))
            for k in range(len(dict1[dict1_keys[y]])):
                placeholder.append(str(dict1[dict1_keys[y]][k]))
            placeholder.sort(key=len)
            biggest.append(placeholder[-1])
        # finds maximum width using loops for the first table
        for y in range(len(dict2_keys)):
            placeholder = []
            placeholder.append(str(dict2_keys[y]))
            for k in range(len(dict2[dict2_keys[y]])):
                placeholder.append(str(dict2[dict2_keys[y]][k]))
            placeholder.sort(key=len)
            biggest2.append(placeholder[-1])
        # print table function is the same as fresh_printer() expect this is for joining two tables

        for k in range(len(dict1_keys)):
            a = int(len(biggest[k])) + 2
            result1 += ("+" + "-" * a)

        for k in range(len(dict2_keys)):
            a = int(len(biggest2[k])) + 2
            result1 += ("+" + "-" * a)
        result1 += (f"+\n")

        for k in range(len(dict1_keys)):
            a = int(len(biggest[k])) + 2
            result1 += ("|{:<{}}").format(" " + dict1_keys[k],a)
        for k in range(len(dict2_keys)):
            a = int(len(biggest2[k])) + 2
            result1 += ("|{:<{}}").format(" " + dict2_keys[k],a)
        result1 += (f"|\n")

        for k in range(len(dict1_keys)):
            a = int(len(biggest[k])) + 2
            result1 += ("+" + "-" * a)

        for k in range(len(dict2_keys)):
            a = int(len(biggest2[k])) + 2
            result1 += ("+" + "-" * a)
        result1 += (f"+\n")

        for i in range(len(joinedList)):  # come back to this
            z = joinedList[i]
            f = joinedListReverse[i]
            for k in dict1.keys():
                a = int(len(biggest[dict1_keys.index(k)])) + 2
                result1 += ("| {:{}}").format(dict1[k][z],a-1)
            for k in dict2.keys():
                a = int(len(biggest2[dict2_keys.index(k)])) + 2
                result1 += ("| {:{}}").format(dict2[k][f],a-1)
            result1 += (f"|\n")

        for k in range(len(dict1_keys)):
            a = int(len(biggest[k])) + 2
            result1 += ("+" + "-" * a)

        for k in range(len(dict2_keys)):
            a = int(len(biggest2[k])) + 2
            result1 += ("+" + "-" * a)

        result1 += (f"+\n")
        result1 += "#######################################################\n"
        print(result1)
    except KeyError as e:
        e =str(e).strip("'")
        if e == onwhat:# Handles missing column errors.
            print(f"####################### JOIN ##########################\nJoın tables {input1} and {input2}\nColumn {e} does not exist\n"
                  f"#######################################################\n")
            pass
        elif  e == input1 or input2:# Handles missing table errors.
            print(f"####################### JOIN ##########################\nJoın tables {input1} and {input2}\nTable {e} does not exist\n"
                  f"#######################################################\n")


def DELETE(database, arg1, row):
    try:
        dict1 = database[arg1]
        if len(row) == 0:
            # If no condition, deletes all rows.
            list1 = list(dict1.keys())
            for i in list1:
                dict1[i] = []
            print(f"###################### DELETE #########################\nall rows are deleted"
                  f"\n######################################################\n")
        else:
            result2 = keysorter(database, arg1, row)#finds interception
            result2 = list(result2)
            for j in dict1.keys():
                for k in result2:
                    dict1[j].remove(dict1[j][k])# removes  rows based on the input(row)
            result1 = fresh_printer(database, arg1)
            print(f"###################### DELETE #########################\nDeleted from '{arg1}' where {row}\n{len(result2)} rows  deleted\n")
            print(f"Table: {arg1}\n"+result1+"######################################################\n")
        return dict1
    except KeyError as e:
        e =str(e).strip("'")
        if e == arg1:# Handles missing table errors.
           print(f"###################### DELETE #########################\nDeleted from '{arg1}' where {row}\nTable '{arg1}' not found\n0 rows deleted\n"
                 f"#######################################################\n")
           pass
        elif e in row.keys():# Handles missing column errors.
            dict1 = database[arg1]
            result1 = f"Deleted from '{arg1}' where {row}\nColumn {e} does not exist\n0 rows deleted\n\n"
            result1 += f"Table: {arg1}\n" + fresh_printer(database, arg1)
            print("###################### DELETE #########################\n"+result1+
                  "\n#######################################################\n")
            return dict1
            pass



def COUNT(database, arg1, where):
    # Counts rows in a table,if no condition is given counts all row
    try:
        if where == "*":#counts all rows
            print(f"###################### COUNT ##########################\n"
                  f"Count: {len(database[arg1][list(database[arg1].keys())[0]])}\n"
                  f"Total number of entries in {arg1} is {len(database[arg1][list(database[arg1].keys())[0]])}"
                  f"\n#######################################################\n")

        else:#counts specified rows
            where = eval(where)
            result1 = keysorter(database, arg1, where)
            result2 = ""
            result2 += f"Count: {len(result1)}\n"
            result2 += f"Total number of entries in {arg1} is {len(result1)}"
            print("###################### COUNT #########################\n"+result2+
                  "\n#####################################################\n")
    except KeyError as e:
        e =str(e).strip("'")
        if e == arg1:# Handles missing table errors.
           print(f"###################### COUNT #########################\nTable {arg1} not found\nTotal number of entries in '{arg1}' is 0"
                 f"\n#####################################################\n")
           pass
        elif e in where.keys():# Handles missing condition errors.
            dict1 = database[arg1]
            result1 = f"Column {e} does not exist\nTotal number of entries in 'students' is 0"
            print ("###################### COUNT #########################\n"+result1+
                   "\n#####################################################\n")
            return dict1
            pass


def remove_empty_columns(database):
    keys_to_remove = []
    for i in database:
        if database[i] == None:
            keys_to_remove.append(i)
    for i in keys_to_remove:
        del database[i]
    return database


def main():
    from sys import argv
    input = argv[1]
    database = {}
    with open(input, 'r') as file:
        text = file.readlines()
        
    #checks the lines one by one  looking for which command to execute
    for i in text:
        i = i.strip()
        list1 = i.split(" ", 2)

        if list1[0] == 'CREATE_TABLE':
            database[list1[1]] = CREATE_TABLE(list1[1], list1[2])

        if list1[0] == 'INSERT':
            database[list1[1]] = INSERT(database, list1[1], list1[2])

        if list1[0] == "SELECT":
            list2 = list1[2].split(" ", 2)
            if list2[1] == 'WHERE':
                SELECT(database, list1[1], eval(list2[2]), list2[0])
            else:#if no condition is specified
                list2 = list1[2].split(" ", 1)
                SELECT(database, list1[1], eval(list2[1]), "")

        if list1[0] == "UPDATE":
            list2 = list1[2].split(" WHERE ", 1)
            database[list1[1]] = UPDATE(database, list1[1], eval(list2[0]), eval(list2[1]))

        if list1[0] == "DELETE":
            if len(list1)<3:#if no condition is specified
                database[list1[1]] =DELETE(database, list1[1], "")
            else:
                list2 = list1[2].split(" ", 1)
                database[list1[1]] = DELETE(database, list1[1], eval(list2[1]))

        if list1[0] == "COUNT":
            list2 = list1[2].split(" ", 1)
            COUNT(database, list1[1], list2[1])

        if list1[0] == "JOIN":
            list2 = list1[1].split(",", 1)
            list3 = list1[2].split(" ", 1)
            JOIN(database, list2[0], list2[1], list3[1])

        # Cleans up invalid tables that were created 
        database=remove_empty_columns(database)

main()