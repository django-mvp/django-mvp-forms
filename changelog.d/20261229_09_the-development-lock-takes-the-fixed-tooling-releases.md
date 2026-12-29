### Security

- The development lock takes the fixed releases of filelock, virtualenv, soupsieve and sqlparse, which closes 57 of the 60 advisories `pip-audit` reported against it. All were in development, documentation and test tooling, never in the package's runtime dependencies.
