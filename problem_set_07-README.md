# Problem Set 07

## Exploring New York Times Bestselling Books

## Background

The New York Times publishes several "bestselling books" lists that list America's most sold books
in various categories. It is a great honor for an author to have a book on a New York Times
Bestselling List.

Learn more: https://www.nytimes.com/books/best-sellers/

Your data this week comes from one NYT bestseller list that is published weekly. Note that it is
very common for a book to remain on the bestselling list for multiple weeks.

- **data-fiction_bestsellers_2025.json** contains the data from the "Hardcover Fiction Bestsellers"
  lists from the last 15 weeks. These lists report the top 15 bestselling hardcover fiction books
  each week.

**Be careful! In the JSON file, you'll see that the bestselling _list_ for a single week is**
**represented by a _dictionary_!** Spend plenty of time acquainting yourself with the data and
keeping your objects straight.

## Data

When read in, the JSON file comprises a **list of dictionaries**. Each dictionary represents the
bestselling books list published for a specific week. **Keys** of note within this "bestsellers
list" dictionary include `"list_name"`, `"published_date"`, `"normal_list_ends_at"`, and `"books"`.
You will be working primarily with the value of the `"books"` key, which is itself a list of book
**dictionaries**.
Review this data structure carefully.

💡 Although the file is large, it is repetitive and fairly clean. We are confident you
can handle it!

Note: The books' prices were randomly generated. In the real data, each price was listed as `"0.00"`.

## Problems

Your goals for `"data-fiction_bestsellers_2025.json"` are to read in the file, clean the book
data within it, and write the cleaned data out to a new JSON file. You will then find the
average price for books in the No. 1 position on the list and the No. 10 position spot on the list.

Then you will score each publisher based on where and how often its books appear on the bestsellers
list. You will create a "scoreboard" dictionary with all the publishers and their scores. You will
write this scoreboard out to a new JSON file.

The program features a number of functions including a `main()` function that serves as the entry
point to the program and orchestrator of the program's work flow.

## Problem 1 (10 Points)

**Task**: Use `read_json` function to read a JSON file and convert it into a Python list or
dictionary.

1. In the `main` function, create a `Path` instance by passing to it the following filename:
   "data-fiction_bestsellers_2025.json". Then call the `Path` object's `resolve()` method to render
   the path absolute. Assign the `Path` object to a variable named `filepath_fiction`.
2. Call the `read_json` function and pass to it the following argument: `filepath_fiction`.
   Assign the return value to a variable named `fiction_bestsellers`.
3. `fiction_bestsellers` is a very large list. Use indexing to assign the first element of the
   list that represents the first week's bestsellers list to the variable `fiction_bestsellers_week_1`

   Uncomment the associated `print` statement and run your code to visualize what the
   `fiction_bestsellers_week_1` dictionary looks like. It _must_ start with:

   ```python
   {
      "display_name": "Hardcover Fiction",
    "list_name": "Hardcover Fiction",
    "list_name_encoded": "hardcover-fiction",
    "previous_published_date": "2025-09-21",
    "published_date": "2025-09-28",
    "next_published_date": "2025-10-05",
    "bestsellers_date": "2025-09-13",
    "normal_list_ends_at": 15,
    "updated": "WEEKLY",
    "list_id": 1,
    "uri": "nyt://bestsellerslist/67d0876f-a648-51e2-b691-48d951653b64",
    "books": [
      {
        "age_group": "",
        "amazon_product_url": "https://www.amazon.com/dp/0385546890?tag=thenewyorktim-20",
        "article_chapter_link": "",
        "asterisk": 0,
        "author": "Dan Brown",
        "book_image": "https://static01.nyt.com/bestsellers/images/9780385546898.jpg",
        "book_image_height": 500,
        "book_image_width": 331,
            ...
   ```

## Problem 2 (10 Points)

**Task**: Implement the functions `clean_book()`. You will use this function later to clean the book
dictionaries within `fiction_bestsellers`.

1. Implement the function named `clean_book`. Review the function's docstring regarding its expected
   behavior, parameters, and return value.

   **Requirements**

   1. First, create an empty dictionary that will become the new book dictionary that you _must_ return.
   2. Next, loop through both the **keys and values** of the `book` dictionary using the appropriate
      dictionary method.
   3. For each key-value pair, pass the **value** to `convert_to_float()`, which has already been
      implemented for your, and assign the function's return value to the new dictionary you created
      using the same key as from the original `book` dictionary.
   4. Outside the loop, return the new dictionary that was created.
2. After implementing `clean_book()`, return to the `main()` function.
3. Uncomment the two `assert` statements. These will test your `clean_book()` function. Confirm
   that `clean_book()` performs as expected and does not throw any errors.

## Problem 3 (10 Points)

**Task**: Implement the function `thin_book()`. You will use this function later to edit down the
book dictionaries withing `fiction_bestsellers`.

1. Implement the function named `thin_book`. Review the function's docstring regarding its expected
   behavior, parameters, and return value.

   **Requirements**

   1. Create an empty dictionary that will become the new book dictionary that you _must_ return.
   2. Next, loop through both the **keys and values** of the `book` dictionary using the appropriate
      dictionary method.
   3. For each key-value pair, check if the key is **in** the `desired_keys` list. If it is, add the
      key and value to the new dictionary.
   4. Outside the loop, return the new dictionary that was created.
2. After implementing `thin_book()`, return to the `main()` function.
3. Uncomment the two `assert` statements. These will test your `thin_book()` function. Confirm
   that `thin_book()` performs as expected and does not throw any errors.

## Problem 4 (10 Points)

**Task**: Clean and edit down the book dictionaries within `fiction_bestsellers` so that they're
easier to work with.

1. Within `main()`, use `clean_book()` and `thin_book()` to clean and thin all the books in each of
   the 15 "bestsellers list" dictionaries in `fiction_bestsellers`.

   **Requirements**

   1. Use a standard `for` loop to loop through the `fiction_bestsellers` list to access the
      dictionaries it contains one at a time (each list element is a dictionary and each dictionary
      corresponds to a single week).
   2. Inside the loop block, access the value corresponding to the `"books"` key from each dictionary
      element and assign this value to a variable named `books` that you can use going forward. Note
      that `books` is also a list of dictionary elements.
   3. Within the loop still, use a nested `for i in range()` with a stop value equal to the length
      of `books`. Within the **nested loop** block, call `clean_book()` on each book dictionary within
      `books` and assign the return value back to the `books` list in its original place. Then, call
      `thin_book()` on each book dictionary within `books` and assign the return value of `thin_book()`
      back to the `books` list in its original place.

      ❗️ When you call `thin_book()`, you _must_ pass `keep_keys` as the second argument
      using a _keyword argument_.

   Your cleaned `fiction_bestsellers_week_1` list _must_ now start with:

   ```python
   {
      'display_name': 'Hardcover Fiction',
      'list_name': 'Hardcover Fiction',
      'list_name_encoded': 'hardcover-fiction',
      'previous_published_date': '2025-09-21',
      'published_date': '2025-09-28',
      'next_published_date': '2025-10-05',
      'bestsellers_date': '2025-09-13',
      'normal_list_ends_at': 15,
      'updated': 'WEEKLY',
      'list_id': 1,
      'uri': 'nyt://bestsellerslist/67d0876f-a648-51e2-b691-48d951653b64',
      'books': [
         {
            'author': 'Dan Brown',
            'description': 'As he searches for the missing noetic scientist he has been seeing, Robert Langdon discovers something regarding a secret project.',
            'price': 0.0,
            'publisher': 'Doubleday',
            'rank': 1,
            'rank_last_week': 0,
            'title': 'THE SECRET OF SECRETS',
            'isbns': [
               {
                  'isbn10': '', 'isbn13': '9780385546898'
               }
            ]
         },
         ...
   ```
2. Assign "stu-clean_fiction_bestsellers_2025.json" to a variable called `filepath`.
3. Call the function `write_json` and pass to it as arguments `filepath` and `fiction_bestsellers`.
   Compare your output file to the test fixture file `fxt-clean_fiction_bestsellers_2025.json`.
   Both files _must_ match, line for line, and character for character.

## Problem 5 (20 Points)

**Task**: Implement a function that finds the average price of the books of a given rank and then
tests your implementation by returning the average price of books ranked number one (`1`) and books
ranked number ten (`10`).

1. Define the function named `get_average_price_by_rank`. Below is a docstring for the function.

   ```python
      """Given a list of bestseller lists and a rank, finds the average price of
         the books of that rank over the 15 weeks of lists. Includes duplicates of
         the same book if that book ranked in the same position multiple times over
         the eight weeks.

         Parameters:
            bestseller_lists (list): list of dictionaries, each dictionary represents
                                    a weekly bestseller list and contains the key "books"
                                    with a value that is a list of book dictionaries.
            rank (int): an integer 1-10 representing the rank of the books of interest
                        such as No. 1 bestsellers (1) or No. 5 bestsellers (5).

         Returns:
            float: the average price (rounded to nearest cent) for all books (including
                  repeats) of the given rank over the eight weeks of lists
    """
   ```

   Copy the docstring and paste it below the function definition line. Review the function's
   docstring regarding its expected behavior, parameters, and return value.

   Continue the function implementation according to the provided docstring and the below requirements.

   **Requirements**

   1. Write the function definition for `get_average_price_by_rank()`. The function should provision
      the parameters in the order described in the docstring.
   2. Assign a sensible starting value to a variable named `total_price`.
   3. Use nested `for` loops to access all the books in the `bestseller_lists` list of dictionaries.
   4. The outer `for` loop should be a standard loop through the `bestseller_lists` list. The
      inner `for` loop should loop through the values from the `"books"` key in each dictionary
      from `bestseller_lists`.

      💡 Use the `"books"` key within subscript notation next to the dictionary name to access
      its corresponding value.
   5. Within the loop, write an `if` statement to compare whether a book's `"rank"`
      (use as a key) is equivalent to the passed in `rank` parameter.

      ❗️ You _must_ perform an equality comparison between the two values.
   6. If the conditional statement evaluates to `True`, add the book's `"price"` (use a key to access
      book's price) to the `total_price` variable using addition assignment.
   7. Once the `total_price` has fully accumulated, outside the loop, compute and return the
      **average** price of the books of the given rank, rounded to two decimal places.

      ❗️ While computing the average price, remember that there are 15 weeks of
      bestsellers lists, so there will be 15 books of each rank.
2. After implementing `get_average_price_by_rank()`, return to the `main()` function.
3. Call the function `get_average_price_by_rank()` and pass to it the `fiction_bestsellers` list
   and the integer `1`, as arguments. Assign the return value to the variable named `rank_1_avg`.

   Uncomment the `assert` statement to ensure you have computed the correct average.

   ❗️ You _must_ use _positional arguments_ in the function call to pass the auto-grader.
4. Call the function `get_average_price_by_rank()` and pass to it the `fiction_bestsellers` list
   and the integer `10`, this time as **keyword arguments** in **_reverse order_**. Assign the return
   value to the variable named `rank_10_avg`.

   Uncomment the `assert` statement to ensure you have computed the correct average.

   ❗️ You _must_ use _keyword arguments_ in _reverse_ order in the function call to pass
   the auto-grader.

## Problem 6 (30 Points)

**Task**: Implement a function that
retrieves all the books for any given publisher. Call the function to find all the books published
by `Doubleday` and print their titles and ranks.

1. Define the function named `get_books_by_publisher`. Below is a docstring for the function.

   ```python
      """Given a publisher and eight weeks of bestseller lists, finds all of the
         books published by the publisher on those eight lists and returns the books
         as a list of dictionaries. Includes repeats if a book remained on the list for
         multiple weeks.

      Parameters:
         bestseller_lists (list): list of dictionaries, each dictionary represents
                                a weekly bestseller list and contains the key "books"
                                with a value that is a list of book dictionaries.
         publisher (str): the name of a book publisher that has a book on at least one
                        of the eight weekly bestseller lists.

         Returns:
            list : list of dictionaries, each representing a book published by the given
                publisher, includes repeats if a book remained on the list for
                multiple weeks
      """
   ```

   Copy the docstring and paste it below the function definition line. Review the function's
   docstring regarding its expected behavior, parameters, and return value.

   Continue the function implementation according to the provided docstring and the below requirements.

   **Requirements**

   1. Write the function definition for `get_books_by_publisher()`. The function should provision
      the parameters in the order described in the docstring.
   2. Implement the accumulator pattern by starting with an empty list. Assign this list to a
      variable name of your choice.
   3. Use nested `for` loops to access all the books in the `bestseller_lists` list of dictionaries.
   4. The outer `for` loop should be a standard loop through the `bestseller_lists` list. The
      inner `for` loop should loop through the values from the `"books"` key in each dictionary
      from `bestseller_lists`.

      💡 Use the `"books"` key within subscript notation next to the dictionary name to access
      its corresponding value.
   5. Within the loop, write an `if` statement to compare a book's `"publisher"`
      (use as a key) and the passed in `publisher` parameter.

      ❗️ You _must_ perform a case-insensitive equality comparison
      between the two values.
   6. If the conditional statement evaluates to `True`, append the `book` dictionary to the
      accumulator list you had previously created.
   7. Outside the loop, return the new list of dictionaries that was created.

      ❗️ The list that this function returns _may_ include dictionaries for the same book
      that come from different weeks' lists. For example, it might include
      `{'rank': 1, 'title': 'Where the Wild Things Are'}` from week 1,
      `{'rank': 1, 'title': 'Where the Wild Things Are'}` from week 3,
      and `{'rank': 8, 'title': 'Where the Wild Things Are'}` from week 4.
2. After implementing `get_books_by_publisher()`, return to the `main()` function.
3. Now, call the function `get_books_by_publisher()` and pass to it the `fiction_bestsellers` list
   and the publisher, `"Doubleday"`. Assign the return value to the variable named `doubleday_books`.
4. Let's make this data a little more readable. Your goal is to print the title and rank for each of
   the books in the `doubleday_books` list. Uncomment the `for` loop and replace the question marks
   `(?)` with expressions that will resolve into the `'title'` and the `'rank'` for each book.

   **Requirements**

   1. You _must_ access the `'title'` from the book dictionary using its associated key.

      ❗️ Note that because the f-string is enclosed in double quotes, you _must_ use
      single quotes when typing the key of the dictionary.
   2. You _must_ access the `'rank'` from the book dictionary using a _dictionary method_.

      ❗️ Note that because the f-string is enclosed in double quotes, you _must_ use
      single quotes when specifying the dictionary key within the dictionary method.

## Problem 7 (40 Points)

**Task**: Implement a function that returns a score for a given book depending on its rank (in one
week's list). Call the function to score the first and penultimate books from `doubleday_books`.

   💡 Please note that "penultimate" refers to "second-to-last" or "next to last".

1. Implement the function named `score_book`. Review the function's docstring regarding its
   expected behavior, parameters, and return value.

   **Requirements**

   1. Use `if - elif - else` statements to sort the book according to its rank, then return the
      appropriate score.
2. After implementing `score_book()`, return to the `main()` function.
3. Call `score_book()` passing it the first book from the `doubleday_books` list using indexing.
   Assign the return value to a variable named `first_book_score`.

   Replace the "?first book title?" substring in the f-string with an expression that will resolve
   to the **first** book's title from the `doubleday_books` list.

   ❗️ Note that because the f-string is enclosed in double quotes, you _must_ use single
   quotes when typing the key of the dictionary.

   Uncomment the `assert` statements to ensure you have computed the correct values.
4. Call `score_book()` passing it the penultimate book from the `doubleday_books` list. Assign the
   return value to a variable named `penultimate_book_score`.

   Replace the "?penultimate book title?" substring in the f-string with an expression that will
   resolve to the **penultimate** book's title from the `doubleday_books` list.

   ❗️ Note that because the f-string is enclosed in double quotes, you _must_ use single
   quotes when typing the key of the dictionary.

   Uncomment the `assert` statements to ensure you have computed the correct values.

## Problem 8 (30 Points)

**Task**: Implement a function that returns a score for a given publisher which is the total of the
scores of all its books over the whole eight week period. Call the function to determine the score
for `Doubleday`.

1. Implement the function named `score_publisher`. Review the function's docstring regarding its
   expected behavior, parameters, and return value.

   **Requirements**

   1. Assign a sensible starting value to a variable named `score`.
   2. Call `get_books_by_publisher()` to access all the books published by the given publisher,
      passing to it the relevant arguments. Loop through the return value of this function call to
      access each `book` using a standard `for` loop.
   3. Within the loop, call `score_book()` on each book returned in the `get_books_by_publisher()`
      list. Add the return value to the `score` variable in each iteration of the loop using addition
      assignment.
   4. Outside the loop, return the `score` variable.
2. After implementing `score_publisher()`, return to the `main()` function.
3. Call `score_publisher()` passing it the `fiction_bestsellers` list and publisher `"Doubleday"`,
   using **keyword arguments** in **_reverse order_**. Assign the return value to a variable named
   `doubleday_score`.

   Uncomment the `assert` statement to ensure you have computed the correct value.

## Problem 9 (35 Points)

**Task**: Implement a function that returns a list of publishers that have appeared in any of the
eight "bestsellers list" dictionaries. Call the function to find which publishers have had a book on
the NYT fiction bestsellers list in the past 15 weeks.

**Requirements**

1. Define the function named `find_publishers`. Below is the docstirng for the function

   ```python
      """Creates a list of the unique publisher names (no repeats) that appear
         throughout the weekly bestseller lists.

      Parameters:
         bestseller_lists (list): list of dictionaries, each dictionary represents
                                 a weekly bestseller list and contains the key "books"
                                 with a value that is a list of book dictionaries.

         Returns:
            list: list of strings; the names of all the publishers that have at least
               one book on a bestseller list for these 15 weeks.
      """
   ```

   Copy the docstring and paste it below the function definition line. Review the function's
   docstring regarding its expected behavior, parameters, and return value.

   Continue the function implementation according to the provided docstring and the below requirements.

   **Requirements**

   1. Write the function definition for `find_publishers()`. The function should provision the
      parameters in the order described in the docstring.
   2. Start with an empty list. Assign this list to a variable name of your choice.
   3. Use nested `'for'` loops to access all the books in the `'bestseller_lists'` list of dictionaries.
   4. The outer `'for'` loop should loop through the `'bestseller_lists'` list, and the inner `'for'`
      loop should loop through the values from the `'books'` key in each dictionary from
      `'bestseller_lists'`.

      💡 Use the `'books'` key within subscript notation to access its corresponding value.
   5. Inside the loop, write an `'if'` statement to check whether a book's `'publisher'` is already
      present in the accumulator list.

      💡 Use the appropriate membership operator to avoid adding duplicates to the list.
   6. If the `'if'` condition evaluates to `True`, append the publisher's name to the accumulator list.
   7. After the loop, return the new list of publishers.
2. After implementing `'find_publishers()'`, return to the `'main()'` function.
3. Call `'find_publishers()'` with the `'fiction_bestsellers'` list. Assign the return value to a
   variable named `'fiction_publishers'`.

   Uncomment the `'assert'` statement to ensure correctness.

## Bonus Challenge
This is a **bonus** problem and is **optional**.
The total points for this problem set remain **220**.
Completing **Problem 10** can earn you **15 extra points** added to your course total.

## Problem 10 (15 Points)

**Task**: Implement a function that returns a dictionary "scoreboard" in which each key is a
publisher and each value is that publisher's score, based on their books' rankings. Call the
function to create a "publisher scoreboard".

1. Implement the function named `create_scoreboard`. Review the function's docstring regarding its
   expected behavior, parameters, and return value.

   **Requirements**

   1. Create an empty dictionary and assign it to a variable named `scoreboard`.
   2. Call `find_publishers()` to access all the publishers that have had a book on the NYT fiction
      bestsellers list in the past 15 weeks, passing to it the relevant argument. Loop through the
      return value of the function call to access each `publisher` using a standard `for` loop.
   3. Within the loop, add a new key-value pair to the `scoreboard` dictionary. The key must be the
      `publisher` loop variable and the value must be the return value of `score_publisher()` when
      passing `bestseller_lists` and the `publisher` loop variable as arguments.
   4. Outside the loop, return the `scoreboard` dictionary.
2. After implementing `create_scoreboard()`, return to the `main()` function.
3. Call `create_scoreboard()` passing it the `fiction_bestsellers` list. Assign the return value to
   a variable named `fiction_publishers_scoreboard`.

   Uncomment the `assert` statement to ensure you have computed the correct value.
4. Assign the value "stu-fiction_publishers_scoreboard_2025.json" to a variable named `filepath`.
5. Call the function `write_json` and pass to it as arguments `filepath` and
   `fiction_publishers_scoreboard`. Compare your output file to the test fixture file
   `fxt-fiction_publishers_scoreboard.json`. Both files _must_ match, line for line, and character
   for character.

## End of Problem Set 07
