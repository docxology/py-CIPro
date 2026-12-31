"""Keep development manuscripts separate from archived release identities."""

import re
from datetime import date

REPOSITORY = "https://github.com/docxology/py-CIPro"


def publication_record(variables, config, citation, zenodo):
    """Validate manuscript, citation and deposit identity before hydration."""
    version = variables["PACKAGE_VERSION"]
    publication = config.get("publication", {})
    doi = publication.get("doi")
    if any(item["version"] != version for item in (config["paper"], citation, zenodo)):
        raise ValueError("Manuscript, citation and Zenodo versions must match the package")
    status = publication.get("release_status", "published")
    if status == "unreleased":
        if publication.get("intended_version") != version:
            raise ValueError("Planned manuscript version must match the package")
        if zenodo.get("doi") or zenodo.get("publication_date"):
            raise ValueError("Development builds cannot claim a Zenodo release DOI or date")
        if doi or citation.get("doi") or citation.get("date-released") or any(
            item.get("type") == "doi" for item in citation.get("identifiers", ())
        ):
            raise ValueError("Development builds cannot claim a release DOI or date")
        url = REPOSITORY
        record = {"release_status": status, "source_url": variables["GITHUB_SOURCE_URL"]}
    elif status == "published":
        if publication.get("intended_version", version) != version:
            raise ValueError("Published and intended versions disagree")
        released = str(citation.get("date-released", ""))
        if not released or date.fromisoformat(released).isoformat() != released:
            raise ValueError("A published citation needs a release date")
        url = f"{REPOSITORY}/releases/tag/v{version}"
        record = {"github_release": url}
        if citation.get("doi") != doi:
            raise ValueError("Citation and manuscript DOIs must agree")
        if doi:
            if not re.fullmatch(r"10\.5281/zenodo\.[1-9][0-9]*", doi):
                raise ValueError("Use the version DOI issued by production Zenodo")
            record.update(doi=doi, doi_url=f"https://doi.org/{doi}")
    else:
        raise ValueError(f"Unknown release status: {status}")
    if citation["url"] != url or not any(
        item["identifier"] == url for item in zenodo["related_identifiers"]
    ):
        raise ValueError("Citation and Zenodo must link to the same repository or release")
    return record
