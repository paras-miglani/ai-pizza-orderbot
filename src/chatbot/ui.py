import panel as pn

from src.chatbot.llm import get_completion
from src.chatbot.memory import context

pn.extension()

panels = []

inp = pn.widgets.TextInput(
    value="Hi",
    placeholder="Enter text here..."
)

button_conversation = pn.widgets.Button(
    name="Chat!",
    button_type="primary"
)


def collect_messages(_):
    prompt = inp.value

    if not prompt.strip():
        return

    inp.value = ""

    context.append({
        "role": "user",
        "content": prompt
    })

    response = get_completion(context)

    context.append({
        "role": "assistant",
        "content": response
    })

    panels.append(
        pn.Row(
            "User:",
            pn.pane.Markdown(prompt, width=600)
        )
    )

    panels.append(
        pn.Row(
            "Assistant:",
            pn.pane.Markdown(response, width=600)
        )
    )

    return pn.Column(*panels)


interactive_conversation = pn.bind(
    collect_messages,
    button_conversation
)

dashboard = pn.Column(
    "AI Pizza OrderBot",
    inp,
    pn.Row(button_conversation),
    pn.layout.Divider(),
    pn.panel(
        interactive_conversation,
        loading_indicator=True,
        height=400
    ),
)