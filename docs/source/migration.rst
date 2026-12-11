Porting older Python examples to PocketSphinx 5
===============================================

If an example imports SphinxBase or uses the older SWIG Python bindings,
the corresponding sources and examples are still available under the
`last-pre-1.0 tag <https://github.com/cmusphinx/pocketsphinx/tree/last-pre-1.0/swig/python>`_.
For new code, install the ``pocketsphinx`` Python package; PocketSphinx 5
does not require a separate SphinxBase installation.

Creating a decoder
------------------

Older examples create a configuration with ``Decoder.default_config()``
and set each option separately, for example ``config.set_int("-samprate",
16000)``. Pass options directly to :class:`pocketsphinx.Decoder` instead.
Use option names without a leading dash and pass Python values, not command
line strings::

    from pocketsphinx import Decoder

    decoder = Decoder(samprate=16000, keyphrase="go forward")

This starts the decoder in keyphrase mode. If you need to inspect or reuse
a configuration before creating the decoder, use :class:`pocketsphinx.Config`::

    from pocketsphinx import Config, Decoder

    config = Config(keyphrase="go forward")
    config["samprate"] = 16000
    decoder = Decoder(config)

Selecting a search at runtime
-----------------------------

When switching between a language model and a keyphrase, adding a named
search and selecting it are two separate operations. Here is the 5.x
equivalent of calling ``set_keyphrase("command", "go forward")`` followed
by ``set_search("command")``::

    from pocketsphinx import Decoder

    decoder = Decoder()
    decoder.add_keyphrase("command", "go forward")
    decoder.activate_search("command")
    assert decoder.current_search() == "command"

    # Switch back to the decoder's original language-model search.
    decoder.activate_search()

Register and switch searches between utterances, not while decoding audio.
