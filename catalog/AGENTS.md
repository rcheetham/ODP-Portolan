# AGENTS.md — OpenDataPhilly in Portolan

Guidance for AI agents and automated clients working with this catalog.

**One rule survives every edit to this file.** Every claim here is either quoted
from a source or measured from the data. If you cannot point at where a fact
came from, it does not belong in this file. An agent acting on an invented join
key or an invented column name produces a confident wrong answer, and nothing
downstream catches it.

## What this catalog holds

Mirrors of OpenDataPhilly datasets, grouped into subcatalogs by topic. The
public root is `https://data.source.coop/opendataphilly/odp-portolan/catalog.json`.
Collections are added in stages. Walk the `child` links from the root for the
current set.

## How to read it

Each collection's `AGENTS.md` gives queries that were run against its published
files. Read the current data at the collection asset named after the
collection, and earlier versions at its `version-<version>` assets.

## Join keys

Each collection's `AGENTS.md` names the keys that join it to other collections.

## Quirks that produce silently wrong answers

Each collection's `AGENTS.md` lists the quirks of its data.

## Structure

Assets and structural links resolve relative to the object that carries them.
The root catalog carries an absolute `self` link to its published URL.
