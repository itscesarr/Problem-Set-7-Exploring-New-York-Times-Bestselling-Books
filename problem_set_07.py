import json
from pathlib import Path

# PROBLEM SET 07


def clean_book(book):
    """Accepts a dictionary representation of a book. Creates an empty dictionary.
    Loops through the keys and values of < book >.

    For each key and value, call < convert_to_float > to make that value a float, if possible.

    Parameters:
        book (dict): dictionary representation of a book on the NYT bestsellers list

    Returns:
        dict: a new, cleaned dictionary representation of the book with "price" now a float
    """

    # TODO 2.1
    new_dictionary = {}

    for key, value in book.items():
        new_dictionary[key] = convert_to_float(value)
    return new_dictionary


def convert_to_float(value):
    """Implements error handling to check if the passed-in value is a NON-INTEGER
    that can be converted to a float.
    If possible, the non-integer value is converted and assigned back to its
    variable.

    Parameters:
        value (any): a value that may be able to be converted to a float. In this
                        case, these are the values from a single book dictionary.
    Returns:
        value (float|any): value will be float, if possible. Otherwise it will returned unchanged.
    """

    try:
        if type(value) is int:
            return value
        else:
            return float(value)
    except:
        return value


def create_scoreboard(bestseller_lists):
    """Creates a new, empty dictionary. Given eight weeks of bestseller lists,
    this function calls < find_publishers > to find all unique publisher names
    from the lists. Then, using < score_publisher > assigns a "publisher name",
    "score" key-value pair to the new dictionary for each publisher. Returns the
    dictionary with publisher names and scores.

    Parameters:
        bestseller_lists (list): list of dictionaries, each dictionary represents
                                a weekly bestseller list and contains the key "books"
                                with a value that is a list of book dictionaries.

    Returns:
        dict: a "scoreboard" of each publisher that appears on the bestseller
                lists and their total scores based on the rankings of their
                books. The keys are strings of publisher's names and the
                values are integer scores.
    """

    # TODO 10.1
    scoreboard = {}

    publishers = find_publishers(bestseller_lists)

    for publisher in publishers:
        scoreboard[publisher] = score_publisher(bestseller_lists, publisher)

    return scoreboard


# TODO 9.1 Define the function find_publishers


def find_publishers(bestseller_lists):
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

    bestseller_publishers = []

    for week in bestseller_lists:
        for book in week["books"]:
            if book["publisher"] not in bestseller_publishers:
                bestseller_publishers.append(book["publisher"])

    return bestseller_publishers


# TODO 5.1 Define the function get_average_price_by_rank


def get_average_price_by_rank(bestseller_lists, rank):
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

    total_price = 0.0

    for week_data in bestseller_lists:
        for book in week_data["books"]:
            if book["rank"] == rank:
                total_price += float(book["price"])

    # Since there are 15 weeks, there are 15 books of each rank
    average_price = round(total_price / 15, 2)
    return average_price


# TODO 6.1 Define the function get_books_by_publisher


def get_books_by_publisher(bestseller_lists, publisher):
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
    published_books = []  # accumulator

    for week_data in bestseller_lists:  # outer loop
        for book in week_data["books"]:  # inner loop
            if book["publisher"].lower() == publisher.lower():
                published_books.append(book)

    return published_books


def read_json(filepath, encoding="utf-8"):
    """Reads a JSON file and converts it to a Python dictionary.

    Parameters:
        filepath (str): a path to the JSON file
        encoding (str): name of encoding used to decode the file

    Returns:
        dict/list: dict or list representations of the decoded JSON document
    """
    with open(filepath, "r", encoding=encoding) as file_obj:
        data = json.load(file_obj)
    return data


def score_book(book):
    """Checks the rank of a book. If the book is rank 1-5, assigns a score
    of 15. If the book rank is 6-10, assigns a score of 10. Rank 11-15, score of 5.

    Parameter:
        book (dict): dictionary representation of a book on the NYT bestsellers list

    Returns:
        int: a score of 15, 10, or 5, depending on the rank of the book.
    """

    # TODO 7.1
    if book["rank"] <= 5:
        return 15
    elif book["rank"] <= 10:
        return 10
    else:
        return 5


def score_publisher(bestseller_lists, publisher):
    """Scores a publisher based on the rank of its books on the 15 weekly
    bestseller lists. Calls < get_books_by_publisher > to find the publisher's
    books, uses < score_book > to find the score for each book and adds that
    to the publisher score. This includes repeat books so that a publisher
    gets credit for a book remaining on the bestseller list for multiple
    weeks.

    Parameters:
        bestseller_lists (list): list of dictionaries, each dictionary represents
                                a weekly bestseller list and contains the key "books"
                                with a value that is a list of book dictionaries.
        publisher (str): the name of a book publisher that has a book on at least one
                        of the eight weekly bestseller lists.

    Returns:
        int: the total scores of all the publisher's books (including repeats) over
        the 15 weeks of bestseller lists
    """

    # TODO 8.1
    score = 0

    publisher_books = get_books_by_publisher(bestseller_lists, publisher)

    for book in publisher_books:
        score += score_book(book)

    return score


def thin_book(book, desired_keys):
    """Accepts a dictionary representation of a book and a list of desired keys.
    Creates an empty dictionary. Loops through the keys and values of < book >.

    For each key and value, if the key is in < desired_keys >, add that key and its
    value to the new dictionary.

    Parameters:
        book (dict): dictionary representation of a book on the NYT bestsellers list
        desired_keys (list): represents which keys should still be in the cleaned book dictionary

    Returns:
        dict: a new dictionary representation of the book with only the desired keys
    """

    # TODO 3.1
    thin_book_dict = {}

    for key, value in book.items():
        if key in desired_keys:
            thin_book_dict[key] = value

    return thin_book_dict


def write_json(filepath, data, encoding="utf-8", indent=2):
    """Serializes object as JSON. Writes content to the provided filepath.

    Parameters:
        filepath (str): the path to the file

        data (dict)/(list): the data to be encoded as JSON and written to
        the file

        encoding (str): name of encoding used to encode the file

        indent (int): number of "pretty printed" indention spaces applied to
        encoded JSON

    Returns:
        None
    """

    with open(filepath, "w", encoding=encoding) as file_obj:
        json.dump(data, file_obj, indent=indent)


def main():
    """Program entry point.

    Parameters:
        None

    Returns:
        None
    """

    # PROBLEM 1
    print("Problem 01")

    # TODO 1.1

    filepath_fiction = Path("data-fiction_bestsellers_2025.json").resolve()

    # TODO 1.2
    fiction_bestsellers = read_json(filepath_fiction)

    # TODO 1.3

    fiction_bestsellers_week_1 = fiction_bestsellers[0]

    print(f"\nFiction Bestsellers Week 1: {fiction_bestsellers_week_1}")

    # PROBLEM 2
    print("Problem 02")

    # TODO 2.3
    assert clean_book({"title": "WRATH OF THE DRAGONS", "price": "22.64"}) == {
        "title": "WRATH OF THE DRAGONS",
        "price": 22.64,
    }
    assert clean_book(fiction_bestsellers[0]["books"][0])["price"] == 46.19

    # PROBLEM 3
    print("Problem 03")

    # TODO 3.3

    assert thin_book(
        {"title": "WRATH OF THE DRAGONS", "publisher": "Delacorte", "price": 22.64}, ["price"]
    ) == {"price": 22.64}
    assert thin_book(fiction_bestsellers[0]["books"][0], ["rank", "isbns", "title"]) == {
        "rank": 1,
        "title": "THE SECRET OF SECRETS",
        "isbns": [{"isbn10": "", "isbn13": "9780385546898"}],
    }

    # Problem 4
    print("Problem 04")

    keep_keys = [
        "rank",
        "rank_last_week",
        "isbns",
        "publisher",
        "description",
        "price",
        "title",
        "author",
    ]

    # TODO 4.1
    for week_data in fiction_bestsellers:
        books = week_data["books"]

        for i in range(len(books)):
            books[i] = clean_book(books[i])
            books[i] = thin_book(books[i], desired_keys=keep_keys)

    print(f"\nCleaned and Thinned Fiction Bestsellers Week 1: {fiction_bestsellers_week_1}")

    # TODO 4.2
    filepath = Path("stu-clean_fiction_bestsellers_2025.json").resolve()

    # TODO 4.3
    write_json(filepath, fiction_bestsellers)

    # PROBLEM 5
    print("Problem 05")

    # TODO 5.3

    rank_1_avg = get_average_price_by_rank(fiction_bestsellers, 1)

    print(f"\nAverage Price of No. 1 Fiction Books: ${rank_1_avg}")
    assert rank_1_avg == 31.32

    # TODO 5.4

    rank_10_avg = get_average_price_by_rank(rank=10, bestseller_lists=fiction_bestsellers)

    print(f"\nAverage Price of No. 10 Fiction Books: ${rank_10_avg}")
    assert rank_10_avg == 33.94

    # PROBLEM 6
    print("Problem 06")

    print("\nDoubleday Books' Rankings")

    # TODO 6.3
    doubleday_books = get_books_by_publisher(fiction_bestsellers, "Doubleday")

    # TODO Uncomment and replace question marks with correct expressions.
    # DO NOT uncomment "fmt: off" and "fmt: on"

    # fmt: off
    for book in doubleday_books:
        print(f"\nTitle: {book['title']}")
        print(f"Rank: {book.get('rank')}")
    # fmt: on

    # PROBLEM 7
    print("Problem 07")

    # TODO 7.3
    first_book_score = score_book(doubleday_books[0])

    # TODO Uncomment and replace "?first book title?" with the correct expression

    # fmt: off
    print(f"\nFirst Doubleday Book: {doubleday_books[0]['title']}; Score: {first_book_score}")
    # fmt: on

    assert doubleday_books[0]["title"] == "THE SECRET OF SECRETS"
    assert first_book_score == 15

    # TODO 7.4

    penultimate_book_score = score_book(doubleday_books[-2])

    # TODO Uncomment and replace "?penultimate book title?" with the correct expression

    # fmt: off
    print(f"\nPenultimate Doubleday Book: {doubleday_books[-2]['title']}; Score: {penultimate_book_score}")

    # fmt: on

    assert doubleday_books[-2]["title"] == "JAMES"
    assert penultimate_book_score == 5

    # PROBLEM 8
    print("Problem 08")

    # TODO 8.3
    doubleday_score = score_publisher(publisher="Doubleday", bestseller_lists=fiction_bestsellers)

    print(f"\nDoubleday Publisher Score: {doubleday_score}")
    assert doubleday_score == 35

    # PROBLEM 9
    print("Problem 09")

    # TODO 9.3
    fiction_publishers = find_publishers(fiction_bestsellers)

    print(f"\nFiction Publishers: {fiction_publishers}")
    assert fiction_publishers == [
        "Doubleday",
        "Harper Voyager",
        "St. Martin's",
        "Soho Crime",
        "Gallery",
        "Random House",
        "Putnam",
        "Ballantine",
        "Atria",
        "Saturday",
        "Little, Brown",
        "Berkley",
        "Simon & Schuster",
        "Forever",
        "Red Tower",
        "Mulholland",
        "Fox News",
        "HarperCollins",
        "MIRA",
        "Scribner",
        "Minotaur",
        "Holt",
        "Ace",
        "Tor",
        "Delacorte",
        "Bantam",
        "Morrow",
        "Bramble",
        "Bloom",
        "Grand Central",
        "Harper",
        "Pamela Dorman",
        "Marysue Rucci",
        "Del Rey",
        "Gallery/Scout",
        "Dutton",
        "Orbit",
        "Atria/Emily Bestler",
        "Random House Worlds",
        "Saga",
        "Little, Brown and Knopf",
        "Penguin Press",
        "Pine & Cedar",
        "Blackstone",
        "Sourcebooks Landmark",
    ]

    # PROBLEM 10
    print("Problem 10")

    # TODO 10.3
    fiction_publishers_scoreboard = create_scoreboard(fiction_bestsellers)

    print(f"\nScoreboard of Fiction Publishers: {fiction_publishers_scoreboard}")
    assert fiction_publishers_scoreboard == {
       'Doubleday': 35,
       'Harper Voyager': 55,
       "St. Martin's": 40,
       'Soho Crime': 15,
       'Gallery': 40,
       'Random House': 25,
       'Putnam': 15,
       'Ballantine': 215,
       'Atria': 190,
       'Saturday': 25,
       'Little, Brown': 85,
       'Berkley': 115,
       'Simon & Schuster': 80,
       'Forever': 80,
       'Red Tower': 170,
       'Mulholland': 15,
       'Fox News': 25,
       'HarperCollins': 30,
       'MIRA': 35,
       'Scribner': 140,
       'Minotaur': 5,
       'Holt': 80,
       'Ace': 50,
       'Tor': 75,
       'Delacorte': 50,
       'Bantam': 60,
       'Morrow': 15,
       'Bramble': 65,
       'Bloom': 40,
       'Grand Central': 25,
       'Harper': 40,
       'Pamela Dorman': 15,
       'Marysue Rucci': 40,
       'Del Rey': 15,
       'Gallery/Scout': 30,
       'Dutton': 30,
       'Orbit': 35,
       'Atria/Emily Bestler': 15,
       'Random House Worlds': 15,
       'Saga': 15,
       'Little, Brown and Knopf': 60,
       'Penguin Press': 25,
       'Pine & Cedar': 10,
       'Blackstone': 5,
       'Sourcebooks Landmark': 5
    }

    # TODO 10.4
    filepath = "stu-fiction_publishers_scoreboard_2025.json"

    # TODO 10.5
    write_json(filepath, fiction_publishers_scoreboard)


# Do not modify or remove this if statement
if __name__ == "__main__":
    main()
