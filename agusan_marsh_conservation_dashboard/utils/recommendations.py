def recommendations(cluster=None):
    mapping={
    'Active Conservationists':['Invite members to peer-lead volunteer coordination and conservation advocacy.','Support mentorship and community-led clean-ups, habitat protection, and awareness activities.'],
    'Emerging Participants':['Offer capacity-building workshops on sustainable farming and fishing.','Provide guided conservation activities and gradual leadership opportunities.'],
    'Passive Bystanders':['Offer accessible entry-level activities, community clean-ups, and local information campaigns.','Use school and barangay outreach to turn awareness into practical participation.']}
    if cluster: return mapping.get(cluster,[])
    return mapping
