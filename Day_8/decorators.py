def decorate_greeting(function):

    def another_fuction(word):

        print('Hello')
        function(word)
        print('GoodBye')
    return another_fuction



def uppercase(text):
     print(text.upper())

@decorate_greeting
def lowercase(text):
    print(text.lower())

uppercase("nice")
