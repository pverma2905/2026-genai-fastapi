from mcp.server.fastmcp import FastMCP

from src.retriever import search_leave


mcp = FastMCP("LeaveServer")


@mcp.tool()
def get_student_leave(student_name: str):

    """
    Get student leave information.
    """

    docs = search_leave(student_name)

    return [
        d.page_content
        for d in docs
    ]


@mcp.tool()
def check_leave_policy(question: str):

    """
    Check leave rules.
    """

    docs = search_leave(question)

    return [
        d.page_content
        for d in docs
    ]


if __name__ == "__main__":
    mcp.run()