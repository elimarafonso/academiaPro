from django import forms


def aplicar_widgets_bootstrap(form):
    for field in form.fields.values():
        widget = field.widget
        if isinstance(widget, (forms.CheckboxInput, forms.CheckboxSelectMultiple)):
            widget.attrs.setdefault('class', 'form-check-input')
        elif isinstance(widget, (forms.Select, forms.SelectMultiple)):
            widget.attrs.setdefault('class', 'form-select')
        elif isinstance(widget, forms.Textarea):
            widget.attrs.setdefault('class', 'form-control')
            widget.attrs.setdefault('rows', 3)
        else:
            widget.attrs.setdefault('class', 'form-control')
