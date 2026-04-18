def render_profile(response, name, bio):
    response.write("<html><body>")
    response.write("<h1>Profile: " + name + "</h1>")
    response.write("<div>" + bio + "</div>")
    response.write("</body></html>")


def render_search_results(response, term, count):
    response.write("<html><body>")
    response.write("<h1>Results for " + term + "</h1>")
    response.write("<p>Found " + str(count) + " items</p>")
    response.write("</body></html>")
