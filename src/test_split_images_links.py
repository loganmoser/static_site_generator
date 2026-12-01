from extract_links_images import extract_markdown_images, extract_markdown_links, split_nodes_image,split_nodes_link
from textnode import TextNode, TextType
import unittest

class TestExtract(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )
    def test_split_images_single(self):
        node = TextNode(
            "Text with ![alt](https://a.com/x.png) end",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("Text with ", TextType.TEXT),
                TextNode("alt", TextType.IMAGE, "https://a.com/x.png"),
                TextNode(" end", TextType.TEXT),
            ],
            split_nodes_image([node]),
        )

    def test_split_images_no_images(self):
        node = TextNode("Just plain text", TextType.TEXT)
        self.assertListEqual([node], split_nodes_image([node]))

    def test_split_images_only_image(self):
        # no empty TEXT nodes should appear
        node = TextNode("![alt](https://a.com/x.png)", TextType.TEXT)
        self.assertListEqual(
            [TextNode("alt", TextType.IMAGE, "https://a.com/x.png")],
            split_nodes_image([node]),
        )

    def test_split_images_at_start_and_end(self):
        node = TextNode(
            "![one](https://a.com/1.png) middle ![two](https://a.com/2.png)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("one", TextType.IMAGE, "https://a.com/1.png"),
                TextNode(" middle ", TextType.TEXT),
                TextNode("two", TextType.IMAGE, "https://a.com/2.png"),
            ],
            split_nodes_image([node]),
        )

    def test_split_images_adjacent(self):
        node = TextNode(
            "![a](https://a.com/1.png)![b](https://a.com/2.png)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("a", TextType.IMAGE, "https://a.com/1.png"),
                TextNode("b", TextType.IMAGE, "https://a.com/2.png"),
            ],
            split_nodes_image([node]),
        )

    def test_split_images_multiple_nodes(self):
        nodes = [
            TextNode("A ![x](https://a.com/x.png)", TextType.TEXT),
            TextNode("B ![y](https://a.com/y.png)", TextType.TEXT),
        ]
        self.assertListEqual(
            [
                TextNode("A ", TextType.TEXT),
                TextNode("x", TextType.IMAGE, "https://a.com/x.png"),
                TextNode("B ", TextType.TEXT),
                TextNode("y", TextType.IMAGE, "https://a.com/y.png"),
            ],
            split_nodes_image(nodes),
        )

    def test_split_images_non_text_node_untouched(self):
        node = TextNode("bold text", TextType.BOLD)
        self.assertListEqual([node], split_nodes_image([node]))

    def test_split_images_empty_list(self):
        self.assertListEqual([], split_nodes_image([]))

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ],
            split_nodes_link([node]),
        )

    def test_split_links_no_links(self):
        node = TextNode("No links here", TextType.TEXT)
        self.assertListEqual([node], split_nodes_link([node]))

    def test_split_links_trailing_text(self):
        node = TextNode("[a](https://a.com) after", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("a", TextType.LINK, "https://a.com"),
                TextNode(" after", TextType.TEXT),
            ],
            split_nodes_link([node]),
        )

    def test_split_links_ignores_images(self):
        # a link splitter should not treat an image as a link
        node = TextNode("see ![img](https://a.com/x.png) here", TextType.TEXT)
        self.assertListEqual([node], split_nodes_link([node]))

    def test_split_links_non_text_node_untouched(self):
        node = TextNode("code", TextType.CODE)
        self.assertListEqual([node], split_nodes_link([node]))

    def test_split_images_then_links(self):
        node = TextNode(
            "![img](https://a.com/x.png) and [link](https://b.com)",
            TextType.TEXT,
        )
        result = split_nodes_link(split_nodes_image([node]))
        self.assertListEqual(
            [
                TextNode("img", TextType.IMAGE, "https://a.com/x.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://b.com"),
            ],
            result,
        )
