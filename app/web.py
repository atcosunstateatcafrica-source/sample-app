from django.utils.safestring import mark_safe


def render_note(note):
    return mark_safe(note.text)                               # problem 15
