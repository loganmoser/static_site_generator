import re
from textnode import TextNode, TextType

def extract_markdown_images(text: str) -> List[tuple[str,str]]:
   return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text:str) -> List[tuple[str,str]]:
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches
   
def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        # If the node is not a text type we don't need to split it by the delimiter
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        end = 0

        for match in re.finditer(r"!\[([^\[\]]*)\]\(([^()]*)\)", text):
            start, match_end = match.span()
            if start > end:
                new_nodes.append(TextNode(text[end:start], TextType.TEXT))

            alt, url = match.groups()
            new_nodes.append(TextNode(alt, TextType.IMAGE, url))
            end = match_end

        if end == 0:
            new_nodes.append(node)
        elif end < len(text):
            new_nodes.append(TextNode(text[end:], TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        # If the node is not a text type we don't need to split it by the delimiter
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        end = 0

        for match in re.finditer(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text):
            start, match_end = match.span()
            if start > end:
                new_nodes.append(TextNode(text[end:start], TextType.TEXT))

            label, url = match.groups()
            new_nodes.append(TextNode(label, TextType.LINK, url))
            end = match_end

        if end == 0:
            new_nodes.append(node)
        elif end < len(text):
            new_nodes.append(TextNode(text[end:], TextType.TEXT))
    return new_nodes
