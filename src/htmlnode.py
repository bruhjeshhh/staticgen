class HTMLNode:
    def __init__(self,tag=None,value=None,children=None,props=None):
        self.tag=tag
        self.value=value
        self.children=children
        self.props=props
    def to_html(self):
        raise NotImplementedError()
    def props_to_html(self):
        if not self.props:
            return ""

        html_props = ""
        for key, value in self.props.items():
            html_props += f' {key}="{value}"'

        return html_props
class LeafNode(HTMLNode):
    def __init__(self,tag,value,props=None):
        children=None
        super().__init__(tag,value,children,props)

    def to_html(self):
       
        if self.value is None:
            raise ValueError("LeafNode must have a value")

        if self.tag is None:
            return self.value

        props_html = self.props_to_html()
        return f"<{self.tag}{props_html}>{self.value}</{self.tag}>"


class ParentNode(HTMLNode):
    def __init__(self,tag,children,props=None):
        value=None
        super().__init__(tag,value,children,props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("ParentNode must have a tag")
        if self.children is None:
            raise ValueError("ParentNode must have a child")
        

        children_html = ""
        for child in self.children:
            children_html += child.to_html()

        return f"<{self.tag}>{children_html}</{self.tag}>"
        

