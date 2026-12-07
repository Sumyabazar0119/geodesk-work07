GeoDesk GIS — Documentation
===========================

GeoDesk-ийн Geo Processing Engine-ийн баримтыг Diátaxis-ийн дагуу дөрвөн
хэсэгт тусад нь хуваасан: тутор, заавар (how-to), лавлах (reference),
тайлбар (explanation).

.. code-block:: python

   from geodesk import ContourGenerator
   from geodesk.terrain import ElevationGrid

   zaisan_dem = ElevationGrid.from_rows(
       "layer_dem_44c1",
       [[1350.0, 1351.0, 1352.0],
        [1351.0, 1352.0, 1353.0],
        [1352.0, 1353.0, 1354.0]],
       cell_size_m=30.0, origin=(650000.0, 5310000.0))

   contour_layer = ContourGenerator(interval_m=1.0).generate(zaisan_dem)
   print(contour_layer.elevations())   # [1351.0, 1352.0, 1353.0]

.. toctree::
   :maxdepth: 1
   :caption: Tutorial (сурах)

   tutorial

.. toctree::
   :maxdepth: 1
   :caption: How-to (даалгавар хийх)

   howto/interval
   howto/nodata
   howto/size

.. toctree::
   :maxdepth: 2
   :caption: Reference (лавлах)

   reference_symbols
   api
   contour_api

.. toctree::
   :maxdepth: 1
   :caption: UX writing (microcopy)

   microcopy

.. toctree::
   :maxdepth: 1
   :caption: Sprint 06 audit

   audit/bhatti_audit_table
   audit/use_verify_cite_log
   audit/technical_debt
