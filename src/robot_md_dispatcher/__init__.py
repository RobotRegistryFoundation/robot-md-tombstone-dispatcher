"""robot_md_dispatcher — TOMBSTONE PACKAGE.

This PyPI distribution exists only so that `pip install robot-md-dispatcher`
keeps working. Importing this package emits a DeprecationWarning and exposes
no API; everything you need is in `robot_md_gateway`.

The tombstone depends on `robot-md-gateway`, so installation pulls in the new
package automatically.
"""

from __future__ import annotations

import warnings

warnings.warn(
    "`robot-md-dispatcher` is deprecated and republished as a tombstone. "
    "Install `robot-md-gateway` directly. The legacy import path "
    "`robot_md_dispatcher` continues to work via the shim that ships in "
    "robot-md-gateway through v0.4.x.",
    DeprecationWarning,
    stacklevel=2,
)

try:
    from robot_md_gateway import *  # noqa: F401,F403
    from robot_md_gateway import __version__ as __version__  # noqa: F401
except ImportError:
    raise ImportError(
        "robot-md-dispatcher tombstone requires robot-md-gateway. "
        "Run: pip install --upgrade robot-md-gateway"
    ) from None
