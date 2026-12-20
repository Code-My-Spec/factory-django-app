from pytest_bdd import when


# pytest-bdd's parse "{text}" cannot match an empty string, so the edit
# feature's `change the text to "" and save` steps need this exact-match step.
@when('I change the text to "" and save')
def _change_to_empty_and_save(request, browser, ctx):
    form = ctx["form"]
    fields = dict(form.fields)
    fields["text"] = ""
    action = form.action or ctx["edit_url"]
    ctx["response"] = browser.post(action, fields)
    if ctx["response"].status_code == 200:
        ctx["form"] = request.module.FormPage(ctx["response"].content.decode())
