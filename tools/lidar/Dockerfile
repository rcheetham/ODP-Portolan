FROM ubuntu:24.04
RUN apt-get update -q && apt-get install -yq curl bzip2 ca-certificates time python3-venv >/dev/null \
 && curl -fsSL https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xj -C /usr/local bin/micromamba \
 && micromamba create -y -q -r /mm -n p -c conda-forge pdal=2.10.2 untwine \
 && python3 -m venv /v && /v/bin/pip install -q laspy lazrs numpy pyproj copclib requests
ENV PATH=/mm/envs/p/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin PROJ_DATA=/mm/envs/p/share/proj GDAL_DATA=/mm/envs/p/share/gdal
