
# import tkinter as tk
# from tkinter import ttk

vista_style = {
    "TFrame": {
        'configure': None,
        'layout': [('Frame.border', {
            'sticky': 'nswe'
        })],
        'map': {}
    },
    "TButton": {
        "configure": {
            "padding": "1 1",
            "anchor": "center",
            "width": "-11"
        },
        "layout": [("Button.button", {
            "sticky": "nswe",
            "children": [("Button.focus", {
                "sticky": "nswe",
                "children": [("Button.padding", {
                    "sticky": "nswe",
                    "children": [("Button.label", {
                        "sticky": "nswe"
                    })]
                })]
            })]
        })],
        "map": {}
    },
    "TLabel": {
        "configure": None,
        "layout": [("Label.border", {
            "sticky": "nswe",
            "border": "1",
            "children": [("Label.padding", {
                "sticky": "nswe",
                "border": "1",
                "children": [("Label.label", {
                        "sticky": "nswe"
                    })]
                })]
            })],
        "map": {}
    },
    "TEntry": {
        "configure": {
            "padding": "1 1 1 1"
        },
        "layout": [("Entry.field", {
            "sticky": "nswe",
            "children": [("Entry.background", {
                "sticky": "nswe",
                "children": [("Entry.padding", {
                    "sticky": "nswe",
                    "children": [("Entry.textarea", {
                        "sticky": "nswe"
                    })]
                })]
            })]
        })],
        "map": {
            "selectforeground": [("!focus",
                "SystemWindowText")
            ],
            "selectbackground": [("!focus",
                "SystemWindow")
            ]
        }
    },
    "TFrame": {
        "configure": None,
        "layout": [("Frame.border", {
                "sticky": "nswe"
            })],
        "map": {}
    },
    "TCheckbutton": {
        "configure": {
            "padding": 2
        },
        "layout": [("Checkbutton.padding", {
            "sticky": "nswe",
            "children": [("Checkbutton.indicator", {
                "side": "left",
                "sticky": ""
            }), ("Checkbutton.focus", {
                "side": "left",
                "sticky": "w",
                "children": [("Checkbutton.label", {
                    "sticky": "nswe"
                })]
            })]
        })],
        "map": {}
    },
    "TRadiobutton": {
        "configure": {
            "padding": 2
        },
        "layout": [("Radiobutton.padding", {
            "sticky": "nswe",
            "children": [("Radiobutton.indicator", {
                "side": "left",
                "sticky": ""
            }), ("Radiobutton.focus", {
                "side": "left",
                "sticky": "",
                "children": [("Radiobutton.label", {
                    "sticky": "nswe"
                })]
            })]
        })],
        "map": {}
    },
    "TCombobox": {
        "configure": {
            "padding": 2
        },
        "layout": [("Combobox.border", {
            "sticky": "nswe",
            "children": [("Combobox.rightdownarrow", {
                "side": "right",
                "sticky": "ns"
            }), ("Combobox.padding", {
                "sticky": "nswe",
                "children": [("Combobox.background", {
                    "sticky": "nswe",
                    "children": [("Combobox.focus", {
                        "sticky": "nswe",
                        "children": [("Combobox.textarea", {
                            "sticky": "nswe"
                        })]
                    })]
                })]
            })]
        })],
        "map": {
            "focusfill": [(
                "readonly",
                "focus",
                "SystemHighlight"
            )],
            "foreground": [(
                "disabled",
                "SystemGrayText"
            ), (
                "readonly",
                "focus",
                "SystemHighlightText"
            )],
            "selectforeground": [(
                "!focus",
                "SystemWindowText"
            )],
            "selectbackground": [(
                "!focus",
                "SystemWindow"
            )]
        }
    },
    "TNotebook": {
        "configure": {
            "tabmargins": "2 2 2 0"
        },
        "layout": [("Notebook.client", {
            "sticky": "nswe"
        })],
        "map": {}
    },
    "TSizegrip": {
        "configure": None,
        "layout": [("Sizegrip.sizegrip", {
            "side": "bottom",
            "sticky": "se"
        })],
        "map": {}
    }
}




bg = "#202535"
new_style = {
    "TScale": {
        "configure": {
            "background": bg,
            "relief": "flat"
        }
    },
    "TButton": {
        "configure": {
            "background": bg,
            "relief": "flat",
            "padding": "1 1",
            "anchor": "center",
            "width": "-11"
        },
        "layout": [("Button.button", {
            "sticky": "nswe",
            "children": [("Button.focus", {
                "sticky": "nswe",
                "children": [("Button.padding", {
                    "sticky": "nswe",
                    "children": [("Button.label", {
                        "sticky": "nswe"
                    })]
                })]
            })]
        })],
        "map": {}
    },
    "TLabel": {
        "configure": {
            "background": bg,
            "relief": "flat"
        },
        "layout": [("Label.border", {
            "sticky": "nswe",
            "border": "1",
            "children": [("Label.padding", {
                "sticky": "nswe",
                "border": "1",
                "children": [("Label.label", {
                        "sticky": "nswe"
                    })]
                })]
            })],
        "map": {}
    },
    "TLabelframe": {
        "configure": {
            "background": bg,
            "relief": "flat"
        }
    },
    "TEntry": {
        "configure": {
            "background": bg,
            "relief": "flat",
            "padding": "1 1 1 1"
        },
        "layout": [("Entry.field", {
            "sticky": "nswe",
            "children": [("Entry.background", {
                "sticky": "nswe",
                "children": [("Entry.padding", {
                    "sticky": "nswe",
                    "children": [("Entry.textarea", {
                        "sticky": "nswe"
                    })]
                })]
            })]
        })],
        "map": {
            "selectforeground": [("!focus",
                "SystemWindowText")
            ],
            "selectbackground": [("!focus",
                "SystemWindow")
            ]
        }
    },
    "TFrame": {
        "configure": {
            "background": bg,
            "relief": "flat"
        },
        "layout": [("Frame.border", {
                "sticky": "nswe"
            })],
        "map": {}
    },
    "TCheckbutton": {
        "configure": {
            "background": bg,
            "relief": "flat",
            "padding": 2
        },
        "layout": [("Checkbutton.padding", {
            "sticky": "nswe",
            "children": [("Checkbutton.indicator", {
                "side": "left",
                "sticky": ""
            }), ("Checkbutton.focus", {
                "side": "left",
                "sticky": "w",
                "children": [("Checkbutton.label", {
                    "sticky": "nswe"
                })]
            })]
        })],
        "map": {}
    },
    "TRadiobutton": {
        "configure": {
            "background": bg,
            "relief": "flat",
            "padding": 2
        },
        "layout": [("Radiobutton.padding", {
            "sticky": "nswe",
            "children": [("Radiobutton.indicator", {
                "side": "left",
                "sticky": ""
            }), ("Radiobutton.focus", {
                "side": "left",
                "sticky": "",
                "children": [("Radiobutton.label", {
                    "sticky": "nswe"
                })]
            })]
        })],
        "map": {}
    },
    "TCombobox": {
        "configure": {
            "background": bg,
            "relief": "flat",
            "padding": 2
        },
        "layout": [("Combobox.border", {
            "sticky": "nswe",
            "children": [("Combobox.rightdownarrow", {
                "side": "right",
                "sticky": "ns"
            }), ("Combobox.padding", {
                "sticky": "nswe",
                "children": [("Combobox.background", {
                    "sticky": "nswe",
                    "children": [("Combobox.focus", {
                        "sticky": "nswe",
                        "children": [("Combobox.textarea", {
                            "sticky": "nswe"
                        })]
                    })]
                })]
            })]
        })],
        "map": {
            "focusfill": [(
                "readonly",
                "focus",
                "SystemHighlight"
            )],
            "foreground": [(
                "disabled",
                "SystemGrayText"
            ), (
                "readonly",
                "focus",
                "SystemHighlightText"
            )],
            "selectforeground": [(
                "!focus",
                "SystemWindowText"
            )],
            "selectbackground": [(
                "!focus",
                "SystemWindow"
            )]
        }
    },
    "TNotebook": {
        "configure": {
            "background": bg,
            "relief": "flat",
            "tabmargins": "2 2 2 0"
        },
        "layout": [("Notebook.client", {
            "sticky": "nswe"
        })],
        "map": {}
    },
    "TSizegrip": {
        "configure": {
            "background": bg,
            "relief": "flat"
        },
        "layout": [("Sizegrip.sizegrip", {
            "side": "bottom",
            "sticky": "se"
        })],
        "map": {}
    }
}
