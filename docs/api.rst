API Reference
=============

Public API
----------

.. automodule:: mdkv
   :members:
   :undoc-members:
   :show-inheritance:

Core Model
----------

.. automodule:: mdkv.core.model
   :members:
   :show-inheritance:

Core Errors
-----------

.. automodule:: mdkv.core.errors
   :members:
   :show-inheritance:

Validation
----------

.. automodule:: mdkv.core.validate
   :members:
   :show-inheritance:

Storage I/O
-----------

.. automodule:: mdkv.storage.io
   :members:
   :show-inheritance:

Storage Schema
--------------

.. automodule:: mdkv.storage.schema
   :members: MDKVManifestModel, TrackManifestModel
   :show-inheritance:

Search
------

.. automodule:: mdkv.services.search
   :members:
   :show-inheritance:

Export
------

.. automodule:: mdkv.services.export
   :members:
   :show-inheritance:

Pandoc Export
-------------

.. automodule:: mdkv.services.pandoc_export
   :members:
   :show-inheritance:

Diff
----

.. automodule:: mdkv.services.diff
   :members:
   :show-inheritance:

Stats
-----

.. automodule:: mdkv.services.stats
   :members:
   :show-inheritance:

Track History
-------------

.. automodule:: mdkv.core.history
   :members:
   :show-inheritance:

Track Type Registry
-------------------

.. automodule:: mdkv.core.registry
   :members:
   :show-inheritance:

Internationalization
--------------------

.. automodule:: mdkv.i18n
   :members:
   :show-inheritance:

Library
-------

.. automodule:: mdkv.library
   :members:
   :show-inheritance:

Demo
----

.. automodule:: mdkv.demo
   :members:
   :show-inheritance:

Common (Logging)
----------------

.. automodule:: mdkv.common.logging
   :members:
   :show-inheritance:

CLI
---

.. automodule:: mdkv.cli.main
   :members:
   :show-inheritance:

GUI Server
----------

With FastAPI 0.170.0 or newer, ``HEAD /api/status`` returns the same status
as ``GET /api/status`` without a response body. MDKV also supports older
FastAPI versions, which may return ``405 Method Not Allowed`` for ``HEAD``.
Use ``GET`` to check status across all supported versions.

.. automodule:: mdkv.gui.server
   :members:
   :show-inheritance:
