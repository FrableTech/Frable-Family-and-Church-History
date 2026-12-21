# Ancestry GEDCOM export

Upload **Frable-Family-Research.ged**. This is a separate GEDCOM 5.5.1 UTF-8 export. The existing website, research chapters, source indexes and archive were not edited or rebuilt for this task.

## Contents

- 50 people, including all 45 existing indexed profiles and five spouses already named in the family accounts.
- 21 family groups and 58 source records cited by those profiles.
- Original catalog names, project IDs, research notes and source URLs where available.
- Five supplementary spouses are Maria Basler/Bassler, Elizabeth Geissinger, Sarah Hiestand, Alice Baus and Edna Mae Cressman. These are reported family relationships, not newly discovered records.
- Existing dates are exported conservatively. Unknown dates are omitted. Conflicting birth years and disputed exact days stay in notes. No ship date is attached as an ancestor's immigration event.

## Research boundaries

The proposed European profiles Peter through Michael are unconnected research candidates, not a proven ancestral chain. Michael is not attached as immigrant Jacob's father. Their former indexed relationships remain in notes and People-Mapping.csv.

Vicki's proposed parentage through George and Geraldine is also held in notes because the indexed evidence identifies in-laws and says biological parentage is unchecked. George and Geraldine remain as separate profiles and a reported couple. They are not deleted.

Margaret Davis is retained as Arthur Sr.'s wife but not assigned as Arthur Jr.'s mother. Alvira is retained as Daniel Ball's wife but not assigned as Rosetta's mother. Anna's proposed sibling relationship and immigrant Jacob's marriage to Anna Landis remain research notes, rather than creating a spouse whose identity is unresolved.

Reported adoption of Lois by D. C. Ball remains a note. No adoptive family is invented. Ship-passenger candidates remain in the website's research archive and are not introduced as relatives in this GEDCOM.

The Family narrator profile uses the existing unnamed placeholder. Married names and alternative spellings are preserved in notes where a structured alternate name was not supplied. Ball is Alvira's known married surname, not an established maiden surname. Do not interpret source-linked parentage as original-record proof for every generation.

## Import into Ancestry

1. Sign in to Ancestry and open the Trees menu.
2. Choose the option to create/manage trees, then **Upload a GEDCOM file**. Labels may vary by interface.
3. Select **Frable-Family-Research.ged** from this directory.
4. Give it a distinctive name, such as **Frable Family Research - December 2026**. Set the tree to private before completing the upload.
5. Review the profiles for Brian and Amanda, the two Jacobs, Thomas Woods and Rosetta, and the unconnected European candidates. Identify yourself as the appropriate person if desired.

Uploading creates a separate tree. Ancestry does not currently offer automatic tree merging. Check an existing tree before creating duplicates. Notes and citations may display differently after import, so inspect them before relying on the imported presentation.

GEDCOM does not embed the screenshot, PDF or photograph files. Upload selected media separately and attach it to the correct person. Originals remain preserved with the website. This export does not contain every website chapter or all 213 project sources, only the 58 sources referenced in the exported profiles and selected immigrant research notes.

Ancestry instructions
https://help.ancestry.com/hc/en-us/articles/53933352542867-Uploading-and-Downloading-Trees
https://help.ancestry.com/hc/en-us/articles/53933332330259-Transferring-Ownership-of-an-Ancestry-Family-Tree

## Validation and reproduction

Run from the project root

    python3 exports/ancestry/build_gedcom.py
    python3 exports/ancestry/validate_gedcom.py

The builder reads the existing CSV indexes and writes only within this export directory. The validator checks syntax, line sizes, character encoding, pointer resolution, reciprocal family references, relationship exclusions and absence of parentage cycles. It is not a full GEDCOM standards validator or a test of Ancestry's importer. No file has been uploaded to Ancestry by the assistant.

For this export, SHA-256 checks confirmed all 101 pre-existing tracked project files were byte-for-byte unchanged. Website preservation is independent of the new Git commit containing only exports/ancestry files.

## If Ancestry shows only Peter

The original GEDCOM contains 50 people but begins with Peter, a deliberately unconnected research candidate. A tree centered on him can appear to contain only him. First use **Find in tree → List of all people**, and search for Brian David Frable or Amanda Woods. If present, select that person and set the tree's home person in Tree Settings. There is no need to upload again merely to change the displayed branch.

Frable-Family-Connected-First.ged is an alternative with the same 50 people, families and sources, starting with the Family narrator placeholder. Record order alone does not guarantee Ancestry's choice of home person. If the imported all-people list truly contains only Peter, try this copy as a separate private test tree and report any import warning. Do not delete the existing tree as part of troubleshooting.

Reproduce the alternative after running build_gedcom.py

    python3 exports/ancestry/start_with_connected_family.py
