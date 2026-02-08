# Program to eliminate reapeated lines from a file


# creating the output file
outputFile = open('UpdatedFile.txt', "w")

# reading the output file
inputFile = open('Reapeated.txt', "r")

# holds lines alredy seen
lines_seen_so_far = set()
print("Eliminating duplicate lines....")
# iterating each line in the file
for line in inputFile:


    # checking if line is unique
    if line not in lines_seen_so_far:

        # write unique line in output file
        outputFile.write(line)

        # adds unique line to lines_seen_so_far
        lines_seen_so_far.add(line)

# closing the file
inputFile.close()
outputFile.close()
