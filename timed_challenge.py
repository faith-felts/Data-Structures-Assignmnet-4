# Pick one question from timed_challenge.txt
# Paste the question as a comment below
# Set a timer for 30 minutes and complete the question!

#3. Remove Duplicates (Keep Order)
#Return the values in the order they first appeared, without duplicates.
#Input: ["apple", "banana", "apple", "kiwi", "banana"]
#Output: ["apple", "banana", "kiwi"]


def remove_duplicates_keep_order(items):
    fruit_list = set()
    unique_fruit = []
    for item in items:
        if item not in fruit_list:
         fruit_list.add(item)
         unique_fruit.append(item)
    return unique_fruit


print(remove_duplicates_keep_order(["apple", "banana", "apple", "kiwi", "banana"]))


# What structure you chose and why
# How the time limit shaped your decision
# What trade-offs or compromises you made under time pressure
#
# When I first approached this problem, my instinct was to use a set by itself, since sets automatically eliminate duplicates. 
# This seemed like the simplest solution, because adding values to a set ensures each element is unique without any extra logic. 
# However, when I tested this approach, I realized that a set does not guarantee the original order of elements. 
# The output included all the unique values, but the order was sometimes different than the order in which they first appeared in the input.
# Since the problem explicitly requires preserving the original order, I needed to adjust my strategy.

# To solve this, I decided to use both a set and a list. 
# The set allows me to quickly check if a value has already been seen (O(1) average time), and the list records the values in the correct sequence. 
# By using both, I was able to achive both uniqueness and order preservation. 
# The runtime is O(n), since each element is processed once, which is efficient enough even for large inputs.

# The trade-off is that I now use two data structures instead of one, which slightly increases memory usage. 
# Still, this compromise provides a clean, reliable, and efficient solution under time constraints.
